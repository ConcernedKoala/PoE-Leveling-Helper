import threading
import queue
import time

import pyttsx3


class TTSWorker(threading.Thread):
    def __init__(self):
        super().__init__(daemon=True)

        self.queue = queue.Queue()
        self.stop_event = threading.Event()

        self.cooldown = 60

        self.last_message = ""
        self.last_message_time = 0

    def run(self):
        while not self.stop_event.is_set():

            try:
                text, priority = self.queue.get(timeout=0.5)

            except queue.Empty:
                continue

            if (
                text == self.last_message
                and not priority
                and time.time() - self.last_message_time
                < self.cooldown
            ):
                continue

            try:
                #
                # IMPORTANT:
                # Create and destroy the engine per message.
                # This prevents pyttsx3/SAPI from locking
                # Windows audio devices.
                #
                engine = pyttsx3.init()

                engine.say(text)
                engine.runAndWait()

                try:
                    engine.stop()
                except Exception:
                    pass

                del engine

                self.last_message = text
                self.last_message_time = time.time()

            except Exception as e:
                print(
                    f"TTS ERROR: {e}"
                )

    def speak(
        self,
        text,
        priority=False
    ):
        if not text:
            return

        self.queue.put(
            (
                text,
                priority
            )
        )

    def stop(self):
        self.stop_event.set()

        try:
            self.queue.put_nowait(
                (
                    "",
                    True
                )
            )
        except Exception:
            pass