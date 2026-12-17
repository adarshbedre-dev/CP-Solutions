import socket
import subprocess
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
STATE_FILE = SCRIPTS_DIR / ".last_push_date"
LOG_FILE = SCRIPTS_DIR / "auto_push.log"
AUTO_PUSH_SCRIPT = SCRIPTS_DIR / "auto_push.py"

CHECK_INTERVAL_SEC = 60


def log(msg: str) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {msg}\n"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line)


def is_online(host: str = "github.com", port: int = 443, timeout: int = 5) -> bool:
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def in_window(now: datetime) -> bool:
    """Returns True if local time is between 11:00 PM (23:00) and 2:00 AM (02:00)."""
    return now.hour >= 23 or now.hour < 2


def main() -> int:
    logged_offline = False
    while True:
        now = datetime.now()
        if not in_window(now):
            return 0

        today = (now - timedelta(hours=3)).strftime("%Y-%m-%d")
        if STATE_FILE.exists() and STATE_FILE.read_text(encoding="utf-8").strip() == today:
            return 0

        if is_online():
            break

        if not logged_offline:
            log("Device offline. Waiting for internet connection (11 PM - 2 AM window)...")
            logged_offline = True
        time.sleep(CHECK_INTERVAL_SEC)

    log("Device is online. Running auto_push.py...")
    python_exe = sys.executable
    # If invoked via pythonw.exe, use python.exe for subprocess or keep sys.executable
    if python_exe.lower().endswith("pythonw.exe"):
        candidate = Path(python_exe).with_name("python.exe")
        if candidate.exists():
            python_exe = str(candidate)

    creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    result = subprocess.run(
        [python_exe, str(AUTO_PUSH_SCRIPT)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        creationflags=creationflags,
    )

    if result.stdout:
        log(f"STDOUT:\n{result.stdout.strip()}")
    if result.stderr:
        log(f"STDERR:\n{result.stderr.strip()}")

    today = (datetime.now() - timedelta(hours=3)).strftime("%Y-%m-%d")
    if result.returncode == 0:
        STATE_FILE.write_text(today, encoding="utf-8")
        log(f"auto_push.py succeeded. Marked {today} as done.")
        return 0

    log(f"auto_push.py failed with exit code {result.returncode}.")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
