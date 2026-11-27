"""JsonBookStorage — сохранение и загрузка книг.

Ответственность: ТОЛЬКО знать, КАК и ГДЕ хранятся данные.
Захочется перейти на SQLite/PostgreSQL — пишем новый класс
с теми же методами save/load, остальной код не трогаем.
"""
import json
from pathlib import Path

from book import Book


class JsonBookStorage:
    def __init__(self, path: str = "books.json"):
        self._path = Path(path)

    def save(self, books: list[Book]) -> None:
        """Записывает список книг в JSON-файл."""
        data = [b.to_dict() for b in books]
        self._path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    def load(self) -> list[Book]:
        """Читает книги из файла (пустой список, если файла нет)."""
        if not self._path.exists():
            return []
        data = json.loads(self._path.read_text(encoding="utf-8"))
        return [Book.from_dict(d) for d in data]
