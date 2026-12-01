import os
import subprocess
import sys
from pathlib import Path


def _run_isolated(tmp_path: Path, body: str, extra_env: dict[str, str] | None = None):
    (tmp_path / "config.yaml").write_text("{}", encoding="utf-8")
    src = Path(__file__).resolve().parents[1] / "src"
    preamble = (
        "import asyncio, logging, os, sys, threading, time\n"
        "from types import SimpleNamespace\n"
        f"sys.path.insert(0, {str(src)!r})\n"
        f"sys._MEIPASS = {str(tmp_path)!r}\n"
    )
    env = os.environ.copy()
    if extra_env:
        env.update(extra_env)
    result = subprocess.run(
        [sys.executable, "-c", preamble + body],
        capture_output=True,
        text=True,
        timeout=30,
        env=env,
    )
    assert result.returncode == 0, result.stdout + "\n" + result.stderr
    return result


def test_controller_init_does_not_leak_rumble_thread_and_disconnect_always_stops_workers(core_tmp_path):
    body = """
from bleak.backends.device import BLEDevice
from bleak.backends.winrt.scanner import RawAdvData
from controller import Controller

async def verify():
    before = {t.name for t in threading.enumerate()}
    dev = BLEDevice("40:44:F7:71:A9:E3", None, RawAdvData(None, None))
    ctrl = Controller(dev, advertised_product_id=0x2069, paired_connection=False)

    # __init__ must not eagerly spawn a 667 Hz RumbleScheduler thread before connect/init.
    rumble_threads = [t for t in threading.enumerate() if t.name.startswith("RumbleScheduler-")]
    assert not rumble_threads, f"Unexpected eager rumble threads: {rumble_threads}"

    # Starting the scheduler explicitly is idempotent.
    ctrl._start_rumble_scheduler()
    t1 = ctrl._rumble_scheduler_thread
    assert t1 is not None and t1.is_alive()
    ctrl._start_rumble_scheduler()
    assert ctrl._rumble_scheduler_thread is t1

    # Even when client is None and interp_running is False, disconnect() must stop workers.
    assert ctrl.client is None
    assert not getattr(ctrl, "interp_running", False)
    await ctrl.disconnect()
    assert not t1.is_alive()
    after = {t.name for t in threading.enumerate()}
    assert after == before

asyncio.run(verify())
"""
    _run_isolated(core_tmp_path, body)


def test_esp32_controller_disconnect_stops_rumble_thread(core_tmp_path):
    body = """
from usb_serial_bridge import ESP32S3Controller
from usb_hid_controller import USBHidController

assert USBHidController is not None

async def verify():
    ctrl = ESP32S3Controller("COM99", channel=0, shared_client=SimpleNamespace(send_fire_and_forget=lambda *a, **k: None))
    assert not [t for t in threading.enumerate() if t.name.startswith("RumbleScheduler-")]
    ctrl._start_rumble_scheduler()
    thread = ctrl._rumble_scheduler_thread
    assert thread is not None and thread.is_alive()
    ctrl.client = None
    await ctrl.disconnect()
    assert not thread.is_alive()

asyncio.run(verify())
"""
    _run_isolated(core_tmp_path, body)


def test_system_bt_failure_cooldown_prevents_retry_storm_and_thread_leak(core_tmp_path):
    body = """
import discoverer
from bleak.backends.device import BLEDevice
from bleak.backends.scanner import AdvertisementData
from bleak.backends.winrt.scanner import RawAdvData
from controller import Controller

async def verify():
    discoverer.GLOBAL_LOCK = asyncio.Lock()
    discoverer.CONNECTION_LOCK = asyncio.Lock()
    discoverer.CONFIG.preserve_switch_pairing = True
    discoverer.CONFIG.esp32_serial_port = ""

    attempts = []

    async def fake_connect_ble(self):
        attempts.append(self.device.address)
        raise RuntimeError("simulated instant WinRT failure")

    orig_connect_ble = Controller.connect_ble
    Controller.connect_ble = fake_connect_ble

    callbacks = []

    class FakeScanner:
        def __init__(self, detection_callback=None, *a, **k):
            self.cb = detection_callback
        async def __aenter__(self):
            if self.cb is not None:
                callbacks.append(self.cb)
            return self
        async def __aexit__(self, *exc):
            return False

    orig_scanner = discoverer.BleakScanner
    discoverer.BleakScanner = FakeScanner
    import utils
    orig_id = utils.get_system_bluetooth_host_identity
    orig_radio = utils.bluetooth_radio_present
    async def fake_id():
        return 0x123456789ABC, "test"
    utils.get_system_bluetooth_host_identity = fake_id
    utils.bluetooth_radio_present = lambda: True

    quit_event = threading.Event()
    task = asyncio.create_task(discoverer.run_discovery(quit_event))
    try:
        for _ in range(50):
            if callbacks:
                break
            await asyncio.sleep(0.02)
        assert callbacks, "FakeScanner callback was never registered"
        cb = callbacks[0]

        dev = BLEDevice("40:44:F7:71:A9:E3", None, RawAdvData(None, None))
        mfg = bytes([0x01, 0x00, 0x03, 0x7E, 0x05, 0x69, 0x20, 0x00, 0x00, 0x00, 0, 0, 0, 0, 0, 0])
        adv = AdvertisementData(
            local_name=None,
            manufacturer_data={0x0553: mfg},
            service_data={},
            service_uuids=[],
            tx_power=None,
            rssi=-50,
            platform_data=(),
        )
        # Fire 20 rapid SYNC advertisements (simulating ~1s of holding SYNC).
        for _ in range(20):
            await cb(dev, adv)
            await asyncio.sleep(0.01)

        # Cooldown must throttle rapid retries to just 1 attempt instead of 20.
        assert len(attempts) == 1, f"Expected 1 attempt during cooldown, got {len(attempts)}"
        rumble_threads = [t for t in threading.enumerate() if t.name.startswith("RumbleScheduler-")]
        assert not rumble_threads, f"Leaked rumble threads: {rumble_threads}"
    finally:
        quit_event.set()
        try:
            await asyncio.wait_for(task, timeout=3.0)
        except Exception:
            task.cancel()
        Controller.connect_ble = orig_connect_ble
        discoverer.BleakScanner = orig_scanner
        utils.get_system_bluetooth_host_identity = orig_id
        utils.bluetooth_radio_present = orig_radio

asyncio.run(verify())
"""
    _run_isolated(core_tmp_path, body)


def test_file_logging_via_env_var(core_tmp_path):
    log_path = core_tmp_path / "diag.log"
    body = """
import controller
controller.logger.warning("synthetic-pairing-warning-123")
controller._log_listener.stop()
"""
    _run_isolated(core_tmp_path, body, extra_env={"SWITCH2_LOG_FILE": str(log_path)})
    assert log_path.is_file()
    assert "synthetic-pairing-warning-123" in log_path.read_text(encoding="utf-8")


def test_frozen_windowed_nullwriter_enables_file_logging(core_tmp_path):
    fake_exe = core_tmp_path / "Switch2Connect_test.exe"
    body = f"""
class NullWriter:
    def write(self, s): return 0
    def flush(self): pass

sys.frozen = True
sys.executable = {str(fake_exe)!r}
sys.stderr = NullWriter()
import controller
controller.logger.info("frozen-windowed-log-ok")
controller._log_listener.stop()
"""
    _run_isolated(core_tmp_path, body)
    log_path = core_tmp_path / "Switch2Connect.log"
    assert log_path.is_file()
    assert "frozen-windowed-log-ok" in log_path.read_text(encoding="utf-8")


def test_system_bt_disconnect_callback_stops_controller_workers(core_tmp_path):
    body = """
import discoverer
from bleak.backends.device import BLEDevice
from bleak.backends.winrt.scanner import RawAdvData
from controller import Controller

async def verify():
    discoverer.GLOBAL_LOCK = asyncio.Lock()
    discoverer.CONNECTION_LOCK = asyncio.Lock()
    discoverer.CONFIG.esp32_serial_port = ""

    class FakeScanner:
        def __init__(self, *a, **k):
            pass
        async def __aenter__(self):
            return self
        async def __aexit__(self, *exc):
            return False

    orig_scanner = discoverer.BleakScanner
    discoverer.BleakScanner = FakeScanner
    import utils
    orig_id = utils.get_system_bluetooth_host_identity
    orig_radio = utils.bluetooth_radio_present
    async def fake_id():
        return 0x123456789ABC, "test"
    utils.get_system_bluetooth_host_identity = fake_id
    utils.bluetooth_radio_present = lambda: True

    quit_event = threading.Event()
    task = asyncio.create_task(discoverer.run_discovery(quit_event))
    try:
        for _ in range(50):
            if discoverer.DISCONNECT_CALLBACK is not None:
                break
            await asyncio.sleep(0.02)
        assert discoverer.DISCONNECT_CALLBACK is not None

        dev = BLEDevice("40:44:F7:71:A9:E3", None, RawAdvData(None, None))
        ctrl = Controller(dev, advertised_product_id=0x2069, paired_connection=False)
        ctrl._start_rumble_scheduler()
        thread = ctrl._rumble_scheduler_thread
        assert thread is not None and thread.is_alive()

        # Also verify None client does not crash disconnected_controller().
        ctrl.client = None
        await discoverer.DISCONNECT_CALLBACK(ctrl)
        assert not thread.is_alive()
    finally:
        quit_event.set()
        try:
            await asyncio.wait_for(task, timeout=3.0)
        except Exception:
            task.cancel()
        discoverer.BleakScanner = orig_scanner
        utils.get_system_bluetooth_host_identity = orig_id
        utils.bluetooth_radio_present = orig_radio

asyncio.run(verify())
"""
    _run_isolated(core_tmp_path, body)
