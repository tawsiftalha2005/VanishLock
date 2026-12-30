import threading
import time

from vanishlock.camera.camera_manager import CameraManager
from vanishlock.detection.hand_detection import HandDetector


class ProtectionMonitor:
    def __init__(self, on_fist_detected):
        self.on_fist_detected = on_fist_detected
        self.camera = CameraManager()
        self.detector = None
        self._stop_event = threading.Event()
        self._thread = None
        self._lock = threading.Lock()

    def start(self):
        with self._lock:
            if self._thread and self._thread.is_alive():
                return

            self._stop_event.clear()
            self._thread = threading.Thread(
                target=self._run,
                daemon=True,
            )
            self._thread.start()

    def stop(self):
        self._stop_event.set()

        thread = self._thread
        if thread and thread.is_alive():
            thread.join(timeout=3)

    def _run(self):
        try:
            if not self.camera.start():
                return

            self.detector = HandDetector()
            last_fist_time = 0

            while not self._stop_event.is_set():
                frame = self.camera.read_frame()

                if frame is None:
                    time.sleep(0.05)
                    continue

                results = self.detector.detect(frame)

                if self.detector.is_right_hand_fist(results):
                    now = time.monotonic()

                    if now - last_fist_time >= 2:
                        last_fist_time = now
                        self.on_fist_detected()

                time.sleep(0.03)

        finally:
            if self.detector is not None:
                self.detector.close()
                self.detector = None

            self.camera.stop()
