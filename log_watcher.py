import os
import re
import time

from PyQt6.QtCore import QThread, pyqtSignal


class ClientLogWatcher(QThread):
    zone_entered = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.log_path = self.find_log_path()

    def find_log_path(self):
        paths = [
            r"E:\Program Files (x86)\Grinding Gear Games\Path of Exile 2 - poe2_production\logs\Client.txt",
            os.path.expanduser(
                r"~/AppData/LocalLow/Grinding Gear Games/Path of Exile/logs/Client.txt"
            ),
            os.path.expanduser(
                r"~/Path of Exile/logs/Client.txt"
            ),
        ]

        for path in paths:
            if os.path.exists(path):
                print(f"Found log file: {path}")
                return path

        return None

    def run(self):
        if not self.log_path:
            print("Client.txt not found")
            return

        print(f"Watching log: {self.log_path}")

        scene_pattern = re.compile(
            r"\[SCENE\]\s+Set Source\s+\[(.*?)\]"
        )

        with open(
            self.log_path,
            "r",
            encoding="utf-8",
            errors="ignore"
        ) as file:

            file.seek(0, os.SEEK_END)

            while not self.isInterruptionRequested():

                position = file.tell()

                line = file.readline()

                if not line:
                    file.seek(position)
                    time.sleep(0.25)
                    continue

                print(f"NEW LOG LINE: {line.strip()}")

                match = scene_pattern.search(line)

                if match is None:
                    continue

                zone_name = match.group(1).strip()

                if not zone_name:
                    continue

                if zone_name == "(null)":
                    continue

                print(f"ZONE DETECTED: {zone_name}")

                self.zone_entered.emit(zone_name)