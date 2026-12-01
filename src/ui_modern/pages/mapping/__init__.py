"""Mapping page and its public dialog entry points."""
from ...i18n import tr
from ...widgets.changes import apply_change
from ...widgets.support import FluentSurface
from PySide6.QtCore import Qt, QRect
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QStackedWidget
from PySide6.QtGui import QAction
from ...widgets.controls import ComboBox
from qfluentwidgets import (ScrollArea, PushButton, TransparentToolButton, FluentIcon, CheckBox,
                            MessageBox, RoundMenu, SearchLineEdit, FlowLayout, SimpleCardWidget, BodyLabel)
from app_core import events
from ...widgets.display import input_display, setting_title
from ...widgets.common import SettingsGroup, Segments
from ...perf import detach_smooth_scroll
from ...qt_bridge import BusBridge
from .rows import MappingRow, OptionPicker
from ...widgets.recording import RecordDialog
from .dialogs import JoystickDialog, DeadzoneDialog, ChangeProfileDialog, ActivationDialog

SHIFT_SCOPE = "in_app_gyro_mode_mappings"
GROUPS = (("shared", "Shared buttons & joysticks"),
          ("back", "Pro Controller back buttons"), ("rail", "Joy-Con rail buttons"),
          ("ir", "Joy-Con IR sensor"), ("gamecube", "GameCube"))
BANDS = (("zl", "l", "zr", "r"), ("minus", "plus", "capt", "home", "c"),
         ("l_joystick", "l_stk", "r_joystick", "r_stk"),
         ("a", "b", "x", "y"), ("up", "down", "left", "right"))


class MappingGrid(FlowLayout):
    """Measure filtered cells even while the stack is showing the other scope."""

    def __init__(self, parent=None, needAni=False, isTight=False):
        super().__init__(parent, needAni=needAni, isTight=isTight)
        self._height_cache = {}
        self._item_heights = {}

    def invalidate(self):
        self._height_cache.clear()
        self._item_heights.clear()
        super().invalidate()

    def heightForWidth(self, width):
        cached = self._height_cache.get(width)
        if cached is not None:
            return cached
        height = self._doLayout(QRect(0, 0, width, 0), False)
        self._height_cache[width] = height
        return height

    def _doLayout(self, rect, move):
        margins = self.contentsMargins()
        width = max(0, rect.width() - margins.left() - margins.right())
        gap = self.horizontalSpacing()
        columns = max(1, (width + gap) // (152 + gap))
        cell_width = min(264, (width - (columns - 1) * gap) // columns)
        y = margins.top()
        column = row_height = 0
        vgap = self.verticalSpacing()
        left = margins.left()
        rx, ry = rect.x(), rect.y()
        heights = self._item_heights
        for index in range(self.count()):
            item = self.itemAt(index)
            # isEmpty() respects explicit filtering even if an ancestor is hidden.
            if item.isEmpty():
                continue
            if column == columns:
                y += row_height + vgap
                column = row_height = 0
            height = heights.get(index)
            if height is None:
                height = item.sizeHint().height()
                heights[index] = height
            if move:
                x = left + column * (cell_width + gap)
                target = QRect(rx + x, ry + y, cell_width, height)
                if item.geometry() != target:
                    item.setGeometry(target)
            if height > row_height:
                row_height = height
            column += 1
        return y + row_height + margins.bottom()


class MappingPage(ScrollArea):
    def __init__(self, core, toast, parent=None):
        super().__init__(parent)
        detach_smooth_scroll(self)
        self.setUpdatesEnabled(False)
        try:
            self._init_ui(core, toast)
        finally:
            self.setUpdatesEnabled(True)

    def _init_ui(self, core, toast):
        self.core, self.toast = core, toast
        self.setObjectName("mapping")
        self.setWidgetResizable(True)
        self.enableTransparentBackground()
        content = FluentSurface("Mapping", self); self.setWidget(content)
        content.setObjectName("mappingContent")
        self.content = content
        box = content.box
        header = QHBoxLayout()
        header.setSpacing(8)
        self.scope_control = Segments(content)
        self.scope_control.sync(("base", "shift"), "base", {"base": "Controller mapping", "shift": "Mode shift"})
        self.changed_only = CheckBox(tr("Show changed only"), content)
        self.search = SearchLineEdit(content); self.search.setPlaceholderText(tr("Search mappings"))
        self.search.setMinimumWidth(128); self.search.setMaximumWidth(210)
        header.addWidget(self.scope_control); header.addStretch(); header.addWidget(self.search); header.addWidget(self.changed_only)
        box.addLayout(header)
        self.scope = None; self.rows = {}; self.groups = {}; self.gc_modes = {}; self.ir_buttons = {}
        self.ir_rows = {}
        self.ir_defaults = {}
        self._gc_options = {}
        self._ir_display = {}
        self._group_cells = {}
        self.stack = QStackedWidget(content); box.addWidget(self.stack)
        self.scope_control.currentItemChanged.connect(self.change_scope)
        self.changed_only.toggled.connect(self.filter_rows)
        self.search.textChanged.connect(self.filter_rows)
        self.cells = {}; self.empty_labels = {}
        self.overflow = TransparentToolButton(FluentIcon.MORE, content)
        self.shift_menu = RoundMenu(parent=self.overflow)
        self.copy = QAction(tr("Copy from controller mapping"), self.shift_menu)
        self.reset_shift = QAction(tr("Reset mode shift mapping"), self.shift_menu)
        self.shift_menu.addActions([self.copy, self.reset_shift])
        self.overflow.setAccessibleName(tr("Mode shift actions"))
        self.overflow.setToolTip(tr("Mode shift actions"))
        self.overflow.setEnabled(False)
        header.addWidget(self.overflow)
        self.overflow.clicked.connect(self.show_shift_menu)
        self.copy.triggered.connect(lambda: self.confirm_shift(tr("Copy controller mapping?"), tr("This replaces the mode shift mappings with controller mappings."), core.settings.copy_controller_mapping_to_mode_shift))
        self.reset_shift.triggered.connect(lambda: self.confirm_shift(tr("Reset mode shift mapping?"), tr("This clears the mode shift mappings and simultaneous inputs."), core.settings.reset_mode_shift_mapping))
        order = {key: idx for idx, key in enumerate(
            [key for band in BANDS for key in band] + ["gl", "gr", "sll", "srl", "slr", "srr", "gc_l_click", "gc_r_click"]
        )}
        for scope in (None, SHIFT_SCOPE):
            panel = QWidget(self.stack); layout = QVBoxLayout(panel); layout.setContentsMargins(0, 0, 0, 0); layout.setSpacing(20)
            groups = {}
            cards = {}
            flows = {}
            for key, title in GROUPS:
                group = SettingsGroup(title, panel); groups[key] = group; layout.addWidget(group)
                card = SimpleCardWidget(group)
                group.addRow(card)
                cards[key] = card
                flow = MappingGrid(card)
                flow.setContentsMargins(16, 12, 16, 16)
                flow.setHorizontalSpacing(16)
                flow.setVerticalSpacing(12)
                flows[key] = flow
                self._group_cells[scope, key] = []
            self.groups[scope] = groups
            view = core.settings.mapping(scope)
            for snapshot in sorted(view.rows, key=lambda s: order.get(s.key, len(order))):
                group_key = snapshot.group if snapshot.group in groups else "shared"
                row = MappingRow(self, snapshot, scope, cards[group_key])
                flows[group_key].addWidget(row)
                self.rows[scope, snapshot.key] = row
                self.cells[scope, snapshot.key] = (row, group_key)
                self._group_cells[scope, group_key].append(row)
            def cell(key, title, control_factory, group):
                widget = QWidget(cards[group])
                cell_box = QVBoxLayout(widget); cell_box.setContentsMargins(0, 0, 0, 0); cell_box.setSpacing(4)
                label = BodyLabel(tr(title), widget)
                control = control_factory(widget)
                control.setAccessibleName(label.text())
                cell_box.addWidget(label); cell_box.addWidget(control)
                control.setMinimumHeight(32)
                flows[group].addWidget(widget)
                self.cells[scope, key] = (widget, group)
                self._group_cells[scope, group].append(widget)
                widget.search_title = (title + ' ' + label.text()).casefold(); widget.control = control
                return widget, control
            _, deadzones = cell("deadzones", "Deadzone settings", lambda p: PushButton(tr("Deadzones…"), p), "shared")
            deadzones.clicked.connect(lambda: self.show_dialog(DeadzoneDialog(core, toast, self.window())))
            _, gc_combo = cell("gc_mode", "Analog trigger 100%", lambda p: ComboBox(p), "gamecube")
            self.gc_modes[scope] = gc_combo
            gc_combo.currentIndexChanged.connect(lambda index, scope=scope: self.set_gc(self.gc_modes[scope].itemData(index), scope))
            _, calibrate = cell("gc_calibration", "Trigger calibration", lambda p: PushButton(tr("Calibrate…"), p), "gamecube")
            calibrate.clicked.connect(self.calibrate_gc)
            gc_flow = flows["gamecube"]
            gc_flow.removeAllWidgets()
            for key in ("gc_calibration", "gc_mode", "gc_l_click", "gc_r_click"):
                if (scope, key) in self.cells:
                    gc_flow.addWidget(self.cells[scope, key][0])
            for side in ("left", "right"):
                ir_widget, button = cell(side + "_ir", side.title() + " IR sensor", lambda p: PushButton(tr("Configure…"), p), "ir")
                self.ir_rows[scope, side] = ir_widget
                button.clicked.connect(lambda _, side=side, scope=scope: self.open_ir(side, scope))
                self.ir_buttons[scope, side] = button
            empty = BodyLabel(tr("No matching mappings"), panel)
            empty.setAlignment(Qt.AlignCenter)
            empty.hide()
            layout.addWidget(empty)
            self.empty_labels[scope] = empty
            layout.addStretch(); self.stack.addWidget(panel)
        self.bridge = BusBridge(core.bus, self, topics=(events.SETTINGS_CHANGED,))
        self.bridge.event.connect(self.apply_event)
        self.destroyed.connect(lambda: self.bridge.close())
        self.sync_reads()

    def show_dialog(self, dialog):
        self.dialog = dialog; dialog.show()
        return dialog

    def change_scope(self, value):
        self.scope = SHIFT_SCOPE if value == "shift" else None
        self.stack.setCurrentIndex(1 if self.scope else 0)
        self.overflow.setEnabled(self.scope is not None)

    def confirm_shift(self, title, text, fn):
        dialog = MessageBox(title, text, self.window())
        dialog.yesButton.setText(tr("Continue"))
        dialog.cancelButton.setText(tr("Cancel"))
        dialog.accepted.connect(lambda: apply_change(self, fn))
        self.show_dialog(dialog)

    def show_shift_menu(self):
        self.shift_menu.exec(self.overflow.mapToGlobal(self.overflow.rect().bottomLeft()))

    def set_gc(self, mode, scope):
        old = next(v.mode for v in self.core.settings.state().gc_triggers if v.scope == scope)
        fn = self.core.settings.set_gc_trigger_mode
        apply_change(self, fn, mode, scope, undo=lambda: apply_change(self, fn, old, scope))

    def configure_mapping(self, key, scope, value):
        if key in ("l_joystick", "r_joystick"):
            dialog = JoystickDialog(self.core, key, scope, value, self.toast, self.window())
        elif value == "Change Profile":
            dialog = ChangeProfileDialog(self.core, self.toast, self.window())
        else:
            dialog = ActivationDialog(self.core, key, self.toast, self.window())
        self.show_dialog(dialog)

    def open_ir(self, side, scope):
        from ..ir import IrSensorDialog
        return self.show_dialog(IrSensorDialog(side, scope, core=self.core, toast=self.toast, parent=self.window()))

    def calibrate_gc(self):
        from ...wizards.calibration import open_gc_trigger_wizard
        self.dialog = open_gc_trigger_wizard(self.core, parent=self.window())
        return self.dialog

    def sync_reads(self):
        self.apply_settings(self.core.settings.state())

    def apply_settings(self, state):
        self._settings_state = state
        was_enabled = self.updatesEnabled()
        if was_enabled:
            self.setUpdatesEnabled(False)
        try:
            for view in state.mappings:
                scope = view.scope
                for snapshot in view.rows:
                    row = self.rows.get((scope, snapshot.key))
                    if row is not None:
                        row.update_snapshot(snapshot)
            for view in state.gc_triggers:
                combo = self.gc_modes[view.scope]
                options = tuple((o.value, setting_title(o.label)) for o in view.options)
                combo.blockSignals(True)
                if self._gc_options.get(view.scope) != options:
                    combo.clear()
                    for value, label in options:
                        combo.addItem(label, userData=value)
                    self._gc_options[view.scope] = options
                target_idx = next((i for i, o in enumerate(view.options) if o.value == view.mode), 0)
                if combo.currentIndex() != target_idx:
                    combo.setCurrentIndex(target_idx)
                combo.blockSignals(False)
            for view in state.ir_sensors:
                key = (view.scope, view.side)
                display = input_display(view.display_text)
                if self._ir_display.get(key) != display:
                    self._ir_display[key] = display
                    button = self.ir_buttons[key]
                    button.setText(button.fontMetrics().elidedText(display, Qt.ElideRight, 145))
                    button.setToolTip(display)
                self.ir_defaults[key] = view.function == "Default"
            self.filter_rows()
        finally:
            if was_enabled:
                self.setUpdatesEnabled(True)

    def filter_rows(self, *_):
        query = self.search.text().casefold().strip()
        changed_only = self.changed_only.isChecked()
        was_enabled = self.updatesEnabled()
        if was_enabled:
            self.setUpdatesEnabled(False)
        try:
            for (scope, key), (cell, _group) in self.cells.items():
                snapshot = getattr(cell, "snapshot", None)
                if snapshot is not None:
                    visible = snapshot.visible
                    if visible and changed_only and snapshot.is_default:
                        visible = False
                    if visible and query and query not in cell._search_text:
                        visible = False
                else:
                    default = self.ir_defaults.get((scope, key.removesuffix("_ir")), False)
                    visible = not (changed_only and default)
                    if visible and query:
                        extra = (cell.control.currentText() if isinstance(cell.control, ComboBox)
                                 else cell.control.toolTip() or cell.control.text()).casefold()
                        visible = query in cell.search_title or query in extra
                if cell.isHidden() == visible:
                    cell.setVisible(visible)
            for scope, groups in self.groups.items():
                any_group = False
                for name, group in groups.items():
                    show_group = any(not cell.isHidden() for cell in self._group_cells[scope, name])
                    if group.isHidden() == show_group:
                        group.setVisible(show_group)
                    if show_group:
                        any_group = True
                empty = self.empty_labels[scope]
                show_empty = not any_group
                if empty.isHidden() == show_empty:
                    empty.setVisible(show_empty)
        finally:
            if was_enabled:
                self.setUpdatesEnabled(True)

    def apply_event(self, topic, payload):
        if topic == events.SETTINGS_CHANGED:
            keys = getattr(payload, "keys", None)
            if keys is None or keys.intersection({"mapping", "joystick", "gc_trigger", "ir_sensor", "gyro", "in_app_gyro"}):
                self.sync_reads()


def create_page(core, toast, parent=None, **kwargs):
    """Lazy page factory used by MainWindow."""
    return MappingPage(core, toast, parent, **kwargs)


__all__ = ["MappingPage", "MappingRow", "OptionPicker", "RecordDialog", "JoystickDialog",
           "DeadzoneDialog", "ActivationDialog", "ChangeProfileDialog", "create_page"]
