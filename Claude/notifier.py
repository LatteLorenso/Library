"""Notifier — отправка уведомлений пользователям.

Ответственность: ТОЛЬКО доставлять сообщения.
Канал доставки (консоль, email, Telegram) легко заменить:
достаточно создать ещё один класс с методом send().
"""
from abc import ABC, abstractmethod


class Notifier(ABC):
    @abstractmethod
    def send(self, user: str, message: str) -> None:
        """Отправляет сообщение пользователю."""


class ConsoleNotifier(Notifier):
    """Простейшая реализация: печатает сообщение в консоль."""

    def send(self, user: str, message: str) -> None:
        print(f"[УВЕДОМЛЕНИЕ для {user}] {message}")
