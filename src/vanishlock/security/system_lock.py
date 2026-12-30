import platform
import subprocess


class SystemLock:
    @staticmethod
    def lock():
        system = platform.system()

        try:
            if system == "Darwin":
                subprocess.run(
                    ["open", "-a", "ScreenSaverEngine"],
                    check=True,
                    timeout=5,
                )
                return True

            if system == "Windows":
                import ctypes
                return bool(ctypes.windll.user32.LockWorkStation())

            return False

        except (subprocess.SubprocessError, OSError, AttributeError):
            return False
