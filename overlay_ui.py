import json
import os

from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QApplication,
    QSlider,
    QFrame,
    QSizeGrip,
)

from PyQt6.QtCore import (
    Qt,
    QPoint,
    pyqtSignal,
)


class OverlayUI(QWidget):
    SETTINGS_FILE = "overlay_settings.json"

    guide_select_requested = pyqtSignal()

    def __init__(self):
        super().__init__()

        self.hidden = False
        self.click_through = False

        self.dragging = False
        self.drag_position = QPoint()

        self.background_alpha = 215

        self.init_ui()
        self.load_settings()

    def init_ui(self):
        self.setWindowTitle(
            "PoE 2 Leveling Overlay"
        )

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
        )

        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )

        self.setMinimumSize(
            320,
            180
        )

        self.resize(
            600,
            420
        )

        outer_layout = QVBoxLayout(self)

        outer_layout.setContentsMargins(
            0,
            0,
            0,
            0
        )

        self.container = QFrame()

        self.container.setObjectName(
            "overlayContainer"
        )

        outer_layout.addWidget(
            self.container
        )

        self.main_layout = QVBoxLayout(
            self.container
        )

        #
        # Header
        #

        header_layout = QHBoxLayout()

        self.header_label = QLabel(
            "PoE 2 Leveling Overlay - Ready"
        )

        self.header_label.setStyleSheet(
            """
            color: white;
            font-size: 20px;
            font-weight: bold;
            """
        )

        header_layout.addWidget(
            self.header_label
        )

        header_layout.addStretch()

        #
        # Guide selector
        #

        self.guide_bar = QWidget()
        guide_layout = QHBoxLayout(self.guide_bar)
        guide_layout.setContentsMargins(0, 0, 0, 0)

        self.guide_name_label = QLabel(
            "guide.json"
        )

        self.load_guide_button = QPushButton(
            "Load Guide"
        )

        self.load_guide_button.clicked.connect(
            self.guide_select_requested.emit
        )

        guide_layout.addWidget(
            self.guide_name_label
        )

        guide_layout.addStretch()

        guide_layout.addWidget(
            self.load_guide_button
        )

        #
        # Main notes
        #

        self.notes_label = QLabel(
            "Waiting for zone change..."
        )

        self.notes_label.setWordWrap(
            True
        )

        self.notes_label.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft
        )

        #
        # Transparency
        #

        self.transparency_label = QLabel(
            "Background Transparency: 85%"
        )

        self.transparency_slider = QSlider(
            Qt.Orientation.Horizontal
        )

        self.transparency_slider.setRange(
            0,
            100
        )

        self.transparency_slider.setTickInterval(
            5
        )

        self.transparency_slider.setSingleStep(
            5
        )

        self.transparency_slider.setValue(
            85
        )

        self.transparency_slider.valueChanged.connect(
            self.update_background_opacity
        )

        #
        # Footer
        #

        footer_layout = QHBoxLayout()

        self.exit_button = QPushButton(
            "Exit"
        )

        self.exit_button.clicked.connect(
            QApplication.instance().quit
        )

        self.resize_grip = QSizeGrip(
            self
        )

        footer_layout.addWidget(
            self.exit_button
        )

        footer_layout.addStretch()

        footer_layout.addWidget(
            self.resize_grip
        )

        #
        # Layout
        #

        self.main_layout.addLayout(
            header_layout
        )

        self.main_layout.addWidget(
            self.guide_bar
        )

        self.main_layout.addWidget(
            self.notes_label,
            stretch=1
        )

        self.main_layout.addWidget(
            self.transparency_label
        )

        self.main_layout.addWidget(
            self.transparency_slider
        )

        self.main_layout.addLayout(
            footer_layout
        )

        self.apply_styles()

    def set_guide_name(
        self,
        guide_name
    ):
        self.guide_name_label.setText(
            guide_name
        )

    def apply_styles(self):
        if self.click_through:
            border = "transparent"
        else:
            border = "#555555"

        self.container.setStyleSheet(
            f"""
            QFrame#overlayContainer {{
                background-color: rgba(
                    20,
                    20,
                    20,
                    {self.background_alpha}
                );

                border: 1px solid {border};

                border-radius: 8px;
            }}

            QLabel {{
                color: white;
                background: transparent;
                font-size: 16px;
            }}

            QPushButton {{
                background-color: #303030;
                color: white;
                border: 1px solid #666666;
                padding: 4px;
                font-size: 14px;
            }}

            QPushButton:hover {{
                background-color: #505050;
            }}

            QSlider::groove:horizontal {{
                height: 6px;
                background: #444444;
            }}

            QSlider::handle:horizontal {{
                background: white;
                width: 14px;
            }}
            """
        )

    def update_background_opacity(
        self,
        value
    ):
        self.background_alpha = int(
            255 * (value / 100)
        )

        self.transparency_label.setText(
            f"Background Transparency: {value}%"
        )

        self.apply_styles()

        self.save_settings()

    def update_guide_display(
        self,
        title,
        notes
    ):
        self.header_label.setText(
            title
        )

        if notes:
            self.notes_label.setText(
                "\n".join(notes)
            )
        else:
            self.notes_label.setText(
                "No guide information available."
            )

    def toggle_visibility(self):
        if self.hidden:
            self.show()
            self.hidden = False
        else:
            self.hide()
            self.hidden = True

    def toggle_click_through(self):
        self.click_through = (
            not self.click_through
        )

        self.setWindowFlag(
            Qt.WindowType.WindowTransparentForInput,
            self.click_through
        )

        if self.click_through:
            self.guide_bar.hide()

            self.transparency_label.hide()
            self.transparency_slider.hide()

            self.exit_button.hide()

            self.resize_grip.hide()
        else:
            self.guide_bar.show()

            self.transparency_label.show()
            self.transparency_slider.show()

            self.exit_button.show()

            self.resize_grip.show()

        self.apply_styles()

        self.show()

        self.save_settings()

    def mousePressEvent(
        self,
        event
    ):
        if self.click_through:
            return

        if (
            event.button()
            == Qt.MouseButton.LeftButton
        ):
            self.dragging = True

            self.drag_position = (
                event.globalPosition().toPoint()
                - self.frameGeometry().topLeft()
            )

            event.accept()

    def mouseMoveEvent(
        self,
        event
    ):
        if (
            self.dragging
            and not self.click_through
        ):
            self.move(
                event.globalPosition().toPoint()
                - self.drag_position
            )

            event.accept()

    def mouseReleaseEvent(
        self,
        event
    ):
        self.dragging = False
        self.save_settings()

    def resizeEvent(
        self,
        event
    ):
        super().resizeEvent(
            event
        )

        self.save_settings()

    def save_settings(self):
        try:
            settings = {
                "x": self.x(),
                "y": self.y(),
                "width": self.width(),
                "height": self.height(),
                "alpha": self.transparency_slider.value(),
                "click_through": self.click_through,
            }

            with open(
                self.SETTINGS_FILE,
                "w",
                encoding="utf-8"
            ) as file:
                json.dump(
                    settings,
                    file,
                    indent=2
                )

        except Exception:
            pass

    def load_settings(self):
        try:
            if not os.path.exists(
                self.SETTINGS_FILE
            ):
                return

            with open(
                self.SETTINGS_FILE,
                "r",
                encoding="utf-8"
            ) as file:
                settings = json.load(
                    file
                )

            self.move(
                settings.get(
                    "x",
                    40
                ),
                settings.get(
                    "y",
                    40
                )
            )

            self.resize(
                settings.get(
                    "width",
                    600
                ),
                settings.get(
                    "height",
                    420
                )
            )

            self.transparency_slider.setValue(
                settings.get(
                    "alpha",
                    85
                )
            )

            if settings.get(
                "click_through",
                False
            ):
                self.toggle_click_through()

        except Exception:
            pass