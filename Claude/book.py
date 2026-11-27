"""Book — модель данных.

Ответственность: ТОЛЬКО хранить данные о книге.
Не знает ни о диске, ни об уведомлениях, ни о логах.
"""
from dataclasses import dataclass, asdict


@dataclass
class Book:
    isbn: str
    title: str
    author: str

    def to_dict(self) -> dict:
        """Превращает книгу в словарь (для сериализации)."""
        return asdict(self)

    @staticmethod
    def from_dict(data: dict) -> "Book":
        """Создаёт книгу из словаря."""
        return Book(**data)
