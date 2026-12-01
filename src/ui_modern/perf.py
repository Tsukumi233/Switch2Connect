"""Lightweight Qt/Fluent rendering caches to eliminate repeated SVG parsing and pixmap work."""
from PySide6.QtCore import QRectF, QSize, Qt
from PySide6.QtGui import QIcon, QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer
from qfluentwidgets import SmoothScrollDelegate, Theme, qconfig
from qfluentwidgets.common import icon as fluent_icon, style_sheet as fluent_style

_INSTALLED = False
_SVG_CACHE = {}
_PIXMAP_CACHE = {}
_ASSET_PIXMAPS = {}
_QSS_FILE_CACHE = {}
_QSS_RENDER_CACHE = {}
_MAX_CACHE = 512


def load_pixmap(path):
    """Return a cached QPixmap for a static image asset path."""
    key = str(path)
    pixmap = _ASSET_PIXMAPS.get(key)
    if pixmap is None:
        pixmap = QPixmap(key)
        if not pixmap.isNull():
            _ASSET_PIXMAPS[key] = pixmap
    return pixmap


def detach_smooth_scroll(area):
    """Disable qfluentwidgets' SmoothScrollDelegate wheel interception on a scroll area."""
    delegate = area.findChild(SmoothScrollDelegate, options=Qt.FindDirectChildrenOnly)
    if delegate is not None:
        area.viewport().removeEventFilter(delegate)


def install_performance_patches():
    """Patch qfluentwidgets SVG icon rendering with bounded DPR-aware pixmap caching."""
    global _INSTALLED
    if _INSTALLED:
        return
    _INSTALLED = True

    orig_write_svg = fluent_icon.writeSvg
    orig_render = fluent_icon.FluentIconBase.render

    def cached_write_svg(iconPath: str, indexes=None, **attributes):
        idx_key = tuple(indexes) if indexes else None
        attr_key = tuple(sorted(attributes.items())) if attributes else ()
        key = (iconPath, idx_key, attr_key)
        cached = _SVG_CACHE.get(key)
        if cached is not None:
            return cached
        result = orig_write_svg(iconPath, indexes, **attributes)
        if len(_SVG_CACHE) >= _MAX_CACHE:
            _SVG_CACHE.clear()
        _SVG_CACHE[key] = result
        return result

    def cached_render(self, painter, rect, theme=Theme.AUTO, indexes=None, **attributes):
        target = QRectF(rect)
        w, h = target.width(), target.height()
        if w <= 0 or h <= 0:
            return
        device = painter.device()
        dpr = float(device.devicePixelRatioF()) if device is not None else 1.0
        pw = max(1, round(w * dpr))
        ph = max(1, round(h * dpr))
        if pw > 256 or ph > 256:
            orig_render(self, painter, rect, theme=theme, indexes=indexes, **attributes)
            return

        icon_path = self.path(theme)
        idx_key = tuple(indexes) if indexes else None
        attr_key = tuple(sorted(attributes.items())) if attributes else ()
        key = (icon_path, idx_key, attr_key, pw, ph)
        pixmap = _PIXMAP_CACHE.get(key)
        if pixmap is None:
            if icon_path.endswith(".svg"):
                source = cached_write_svg(icon_path, indexes, **attributes).encode("utf-8") if attributes else icon_path
                pixmap = QPixmap(pw, ph)
                pixmap.fill(Qt.transparent)
                p = QPainter(pixmap)
                p.setRenderHint(QPainter.Antialiasing)
                renderer = QSvgRenderer(source)
                renderer.render(p, QRectF(0, 0, pw, ph))
                p.end()
                pixmap.setDevicePixelRatio(dpr)
            else:
                qicon = QIcon(icon_path)
                pixmap = qicon.pixmap(QSize(max(1, round(w)), max(1, round(h))), dpr)
            if len(_PIXMAP_CACHE) >= _MAX_CACHE:
                _PIXMAP_CACHE.clear()
            _PIXMAP_CACHE[key] = pixmap

        if painter.transform().isRotating() and not (painter.renderHints() & QPainter.SmoothPixmapTransform):
            painter.save()
            painter.setRenderHint(QPainter.SmoothPixmapTransform, True)
            painter.drawPixmap(target, pixmap, QRectF(0, 0, pixmap.width(), pixmap.height()))
            painter.restore()
        else:
            painter.drawPixmap(target, pixmap, QRectF(0, 0, pixmap.width(), pixmap.height()))

    fluent_icon.writeSvg = cached_write_svg
    fluent_icon.FluentIconBase.render = cached_render

    orig_get_qss_file = fluent_style.getStyleSheetFromFile
    orig_render_qss = fluent_style.renderQss

    def cached_get_qss_file(file):
        if isinstance(file, str) and file.startswith(":/"):
            cached = _QSS_FILE_CACHE.get(file)
            if cached is not None:
                return cached
            qss = orig_get_qss_file(file)
            _QSS_FILE_CACHE[file] = qss
            return qss
        return orig_get_qss_file(file)

    def cached_render_qss(qss: str):
        theme_color = qconfig.get(qconfig.themeColor)
        color_key = theme_color.name() if hasattr(theme_color, "name") else str(theme_color)
        key = (qss, qconfig.theme.value, color_key, tuple(qconfig.get(qconfig.fontFamilies)))
        cached = _QSS_RENDER_CACHE.get(key)
        if cached is not None:
            return cached
        rendered = orig_render_qss(qss)
        if len(_QSS_RENDER_CACHE) >= _MAX_CACHE:
            _QSS_RENDER_CACHE.clear()
        _QSS_RENDER_CACHE[key] = rendered
        return rendered

    fluent_style.getStyleSheetFromFile = cached_get_qss_file
    fluent_style.renderQss = cached_render_qss

    orig_watcher_filter = fluent_style.CustomStyleSheetWatcher.eventFilter
    orig_set_custom = fluent_style.CustomStyleSheet.setCustomStyleSheet
    _skip_custom_qss = [False]

    def fast_watcher_filter(self, obj, e):
        if _skip_custom_qss[0]:
            return False
        return orig_watcher_filter(self, obj, e)

    def fast_set_custom(self, lightQss: str, darkQss: str):
        _skip_custom_qss[0] = True
        try:
            self.setLightStyleSheet(lightQss)
        finally:
            _skip_custom_qss[0] = False
        self.setDarkStyleSheet(darkQss)
        return self

    fluent_style.CustomStyleSheetWatcher.eventFilter = fast_watcher_filter
    fluent_style.CustomStyleSheet.setCustomStyleSheet = fast_set_custom
