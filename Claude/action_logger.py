"""ActionLogger — журнал действий.

Ответственность: ТОЛЬКО записывать «кто, когда и что сделал».
"""
from datetime import datetime
from pathlib import Path


class ActionLogger:
    def __init__(self, path: str = "library.log"):
        self._path = Path(path)

    def log(self, user: str, action: str) -> None:
        """Добавляет строку в лог: время, пользователь, действие."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        line = f"{timestamp} | {user} | {action}"
        with self._path.open("a", encoding="utf-8") as f:
            f.write(line + "\n")
        print(f"[ЛОГ] {line}")
