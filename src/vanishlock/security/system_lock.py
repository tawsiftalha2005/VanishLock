import subprocess
import platform


class SystemLock:
    @staticmethod
    def lock():
        if platform.system() != "Darwin":
            return False

        try:
            subprocess.run(
                ["open", "-a", "ScreenSaverEngine"],
                check=True,
                timeout=5,
            )
            return True

        except (subprocess.SubprocessError, OSError):
            return False
