import sys
import json
import os

from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QFileDialog,
)

from PyQt6.QtCore import (
    QObject,
    pyqtSignal,
)

from pynput import keyboard

from tts_engine import TTSWorker
from log_watcher import ClientLogWatcher
from guide_parser import GuideParser

import overlay_ui


class GlobalHotkeys(QObject):
    toggle_visibility = pyqtSignal()
    repeat_last_tts = pyqtSignal()
    toggle_click_through = pyqtSignal()

    def __init__(self):
        super().__init__()

        self.hotkeys = keyboard.GlobalHotKeys({
            "<f12>": self.toggle_visibility.emit,
            "<f11>": self.toggle_click_through.emit,
            "<ctrl>+<shift>+r": self.repeat_last_tts.emit,
        })

        self.hotkeys.start()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.guide_data = {}
        self.guide_parser = None
        self.guide_file = "guide.json"

        self.overlay = overlay_ui.OverlayUI()
        self.overlay.show()

        self.overlay.guide_select_requested.connect(
            self.select_guide_file
        )

        self.tts_worker = TTSWorker()
        self.tts_worker.start()

        self.log_watcher = ClientLogWatcher()

        self.global_hotkeys = GlobalHotkeys()

        self.global_hotkeys.toggle_visibility.connect(
            self.toggle_visibility
        )

        self.global_hotkeys.repeat_last_tts.connect(
            self.repeat_last_tts
        )

        self.global_hotkeys.toggle_click_through.connect(
            self.toggle_click_through
        )

        self.log_watcher.zone_entered.connect(
            self.on_zone_changed
        )

        self.load_guide_data()

        self.log_watcher.start()

    def select_guide_file(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self,
            "Select Guide",
            "",
            "JSON Files (*.json)"
        )

        if not file_name:
            return

        self.guide_file = file_name

        self.load_guide_data()

    def load_guide_data(self):
        try:

            with open(
                self.guide_file,
                "r",
                encoding="utf-8"
            ) as file:

                self.guide_data = json.load(
                    file
                )

            self.guide_parser = GuideParser(
                self.guide_data
            )

            build_name = self.guide_data.get(
                "build_name",
                "Unknown Build"
            )

            filename = os.path.basename(
                self.guide_file
            )

            self.overlay.set_guide_name(
                filename
            )

            print(
                f"Guide loaded: {build_name}"
            )

        except Exception as e:

            print(
                f"Guide load error: {e}"
            )

            self.guide_data = {}
            self.guide_parser = None

    def on_zone_changed(
        self,
        zone_name
    ):
        notes = []
        zone_tts = None

        if self.guide_parser:
            notes = (
                self.guide_parser.get_zone_notes(
                    zone_name
                )
            )

            zone_tts = (
                self.guide_parser.get_zone_tts(
                    zone_name
                )
            )

        self.overlay.update_guide_display(
            zone_name,
            notes
        )

        if zone_tts:
            self.tts_worker.speak(
                zone_tts,
                priority=True
            )

    def toggle_visibility(self):
        self.overlay.toggle_visibility()

    def repeat_last_tts(self):
        if self.tts_worker.last_message:

            self.tts_worker.speak(
                self.tts_worker.last_message,
                priority=True
            )

    def toggle_click_through(self):
        self.overlay.toggle_click_through()

    def closeEvent(
        self,
        event
    ):
        try:
            self.overlay.save_settings()
        except Exception:
            pass

        try:
            self.tts_worker.stop()
        except Exception:
            pass

        try:
            self.log_watcher.requestInterruption()
            self.log_watcher.wait()
        except Exception:
            pass

        event.accept()


if __name__ == "__main__":
    app = QApplication(
        sys.argv
    )

    window = MainWindow()

    sys.exit(
        app.exec()
    )