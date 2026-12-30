import threading
import time

from vanishlock.camera.camera_manager import CameraManager
from vanishlock.detection.hand_detection import HandDetector
from vanishlock.detection.walk_away_detection import WalkAwayDetector


class ProtectionMonitor:
    def __init__(
        self,
        on_fist_detected,
        is_fist_enabled,
        on_walk_away_detected,
        is_walk_away_enabled,
    ):
        self.on_fist_detected = on_fist_detected
        self.is_fist_enabled = is_fist_enabled
        self.on_walk_away_detected = on_walk_away_detected
        self.is_walk_away_enabled = is_walk_away_enabled

        self.camera = CameraManager()
        self.detector = None
        self.walk_away_detector = None

        self._stop_event = threading.Event()
        self._ready_event = threading.Event()
        self._thread = None
        self._startup_success = False
        self._lock = threading.Lock()

    def start(self):
        with self._lock:
            if self._thread and self._thread.is_alive():
                return self._startup_success

            self._stop_event.clear()
            self._ready_event.clear()
            self._startup_success = False

            self._thread = threading.Thread(
                target=self._run,
                daemon=True,
            )
            self._thread.start()

        if not self._ready_event.wait(timeout=5):
            self.stop()
            return False

        return self._startup_success

    def stop(self):
        self._stop_event.set()

        thread = self._thread
        if thread and thread.is_alive():
            thread.join(timeout=3)

    def _run(self):
        fist_was_detected = False
        face_was_detected = False
        missing_face_frames = 0
        required_missing_frames = 5

        try:
            if not self.camera.start():
                return

            self.detector = HandDetector()
            self.walk_away_detector = WalkAwayDetector()

            self._startup_success = True
            self._ready_event.set()

            while not self._stop_event.is_set():
                frame = self.camera.read_frame()

                if frame is None:
                    time.sleep(0.05)
                    continue

                if self.is_fist_enabled():
                    results = self.detector.detect(frame)
                    fist_detected = self.detector.is_right_hand_fist(results)

                    if fist_detected and not fist_was_detected:
                        self.on_fist_detected()

                    fist_was_detected = fist_detected
                else:
                    fist_was_detected = False

                if self.is_walk_away_enabled():
                    user_away = self.walk_away_detector.is_user_away(frame)

                    if not user_away:
                        face_was_detected = True
                        missing_face_frames = 0

                    elif face_was_detected:
                        missing_face_frames += 1

                        if missing_face_frames >= required_missing_frames:
                            self.on_walk_away_detected()
                            face_was_detected = False
                            missing_face_frames = 0
                else:
                    face_was_detected = False
                    missing_face_frames = 0

                time.sleep(0.03)

        except Exception:
            self._startup_success = False

        finally:
            self._ready_event.set()

            if self.detector is not None:
                self.detector.close()
                self.detector = None

            if self.walk_away_detector is not None:
                self.walk_away_detector.close()
                self.walk_away_detector = None

            self.camera.stop()
