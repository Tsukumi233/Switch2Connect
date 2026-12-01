"""Regression tests for UI performance optimizations and caches."""
from types import SimpleNamespace
from PySide6.QtCore import QRectF
from PySide6.QtGui import QImage, QPainter
from qfluentwidgets import FluentIcon, Theme, setTheme

from app_core import events
from app_core.bus import EventBus
from app_core.services.settings import SettingsService
from app_core.ui_port import ScriptedUiPort
from ui_modern import perf
from ui_modern.qt_bridge import BusBridge


def test_fluent_icon_pixmap_cache_reuses_entries_and_respects_theme(app):
    perf.install_performance_patches()
    perf.install_performance_patches()  # idempotent
    perf._PIXMAP_CACHE.clear()

    image = QImage(32, 32, QImage.Format_ARGB32_Premultiplied)
    image.fill(0)
    painter = QPainter(image)
    try:
        setTheme(Theme.LIGHT)
        FluentIcon.SETTING.render(painter, QRectF(4, 4, 16, 16))
        size_after_first = len(perf._PIXMAP_CACHE)
        assert size_after_first == 1

        # Repeating the same icon/rect/theme hits the cache without adding entries.
        FluentIcon.SETTING.render(painter, QRectF(4, 4, 16, 16))
        assert len(perf._PIXMAP_CACHE) == size_after_first

        # Switching theme caches a distinct entry.
        setTheme(Theme.DARK)
        FluentIcon.SETTING.render(painter, QRectF(4, 4, 16, 16))
        assert len(perf._PIXMAP_CACHE) == size_after_first + 1
    finally:
        painter.end()
        setTheme(Theme.LIGHT)


def test_bus_bridge_selective_topics_only_subscribes_requested(app, pump):
    bus = EventBus()
    bridge = BusBridge(bus, topics=(events.PROFILES_CHANGED,))
    received = []
    bridge.event.connect(lambda topic, payload: received.append((topic, payload)))
    try:
        bus.publish(events.CONTROLLERS_CHANGED, ("ignored",))
        bus.publish(events.SETTINGS_CHANGED, events.SettingsChanged())
        bus.publish(events.PROFILES_CHANGED, "active")
        pump()
        assert received == [(events.PROFILES_CHANGED, "active")]
    finally:
        bridge.close()


def test_settings_service_changed_rebuilds_once_and_caches_options():
    import importlib.util
    from pathlib import Path

    spec = importlib.util.spec_from_file_location(
        "perf_settings_fakes", Path(__file__).parents[1] / "app_core/test_settings_service.py"
    )
    fakes = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fakes)

    bus = EventBus()
    service = SettingsService(
        bus,
        fakes.InlineExecutor(),
        ScriptedUiPort(),
        SimpleNamespace(config=fakes.Config()),
        catalogue=fakes.catalogue(),
    )

    rebuilds = 0
    orig_rebuild = service._rebuild

    def counted_rebuild():
        nonlocal rebuilds
        rebuilds += 1
        return orig_rebuild()

    service._rebuild = counted_rebuild
    service.set_mapping("a", "B", None)
    assert rebuilds == 1
    # Cached option tuples return the identical object for the same category.
    assert service._options(False) is service._options(False)
    assert service._options(True) is service._options(True)


def test_main_window_disables_page_slide_animation(window):
    w, _ = window
    assert not w.stackedWidget.view.isAnimationEnabled
