import cv2


class CameraManager:
    def __init__(self, camera_index=0):
        self.camera_index = camera_index
        self.capture = None

    def start(self):
        if self.capture is not None and self.capture.isOpened():
            return True

        self.capture = cv2.VideoCapture(self.camera_index)

        if not self.capture.isOpened():
            self.capture.release()
            self.capture = None
            return False

        return True

    def read_frame(self):
        if self.capture is None or not self.capture.isOpened():
            return None

        success, frame = self.capture.read()

        if not success:
            return None

        return frame

    def stop(self):
        if self.capture is not None:
            self.capture.release()
            self.capture = None

    def is_running(self):
        return self.capture is not None and self.capture.isOpened()