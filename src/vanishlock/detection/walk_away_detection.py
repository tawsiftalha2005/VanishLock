import cv2
import mediapipe as mp


class WalkAwayDetector:
    def __init__(self, min_detection_confidence=0.6):
        self.detector = mp.solutions.face_detection.FaceDetection(
            model_selection=0,
            min_detection_confidence=min_detection_confidence,
        )

    def is_user_away(self, frame):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.detector.process(rgb_frame)
        return not bool(results.detections)

    def close(self):
        self.detector.close()
