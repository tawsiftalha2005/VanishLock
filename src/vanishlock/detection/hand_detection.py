import cv2
import mediapipe as mp
import math


class HandDetector:
    def __init__(self, min_detection_confidence=0.7):
        self.mp_hands = mp.solutions.hands
        self.detector = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=0.6,
        )

    def detect(self, frame):
        mirrored_frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(mirrored_frame, cv2.COLOR_BGR2RGB)
        return self.detector.process(rgb_frame)

    def _distance(self, point_a, point_b):
        return math.sqrt(
            (point_a.x - point_b.x) ** 2
            + (point_a.y - point_b.y) ** 2
            + (point_a.z - point_b.z) ** 2
        )

    def is_right_hand_fist(self, results):
        if not results.multi_hand_landmarks:
            return False

        for landmarks, handedness in zip(
            results.multi_hand_landmarks,
            results.multi_handedness,
        ):
            if handedness.classification[0].label != "Right":
                continue

            points = landmarks.landmark
            wrist = points[0]

            finger_pairs = [
                (8, 6),
                (12, 10),
                (16, 14),
                (20, 18),
            ]

            closed_fingers = 0

            for tip, pip in finger_pairs:
                tip_distance = self._distance(points[tip], wrist)
                pip_distance = self._distance(points[pip], wrist)

                if tip_distance < pip_distance * 1.25:
                    closed_fingers += 1

            thumb_tip = points[4]
            index_mcp = points[5]
            index_tip = points[8]

            thumb_closed = (
                self._distance(thumb_tip, index_mcp)
                < self._distance(index_tip, index_mcp) * 0.55
            )

            return closed_fingers >= 3 and thumb_closed

        return False

    def close(self):
        self.detector.close()
