"""
Полный минимальный пример событийной модели (in-process).

Как читать:
- TicketingService создаёт заявку и публикует TicketCreated.
- WorkflowService подписан на TicketCreated и выставляет статус NEW.
- NotificationsService подписан на TicketCreated и "отправляет уведомление".
- Никакого мониторинга словарей: publish() сразу вызывает подписчиков.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from collections import defaultdict
from typing import Any, Callable, DefaultDict, Dict, List, Type, TypeVar
from uuid import uuid4


# -------------------------
# 1) События (факты)
# -------------------------

@dataclass(frozen=True)
class Event:
    """Базовый тип события: имя, время и полезная нагрузка."""
    name: str
    occurred_at: datetime
    payload: Dict[str, Any]


@dataclass(frozen=True)
class TicketCreated(Event):
    """Факт: заявка создана."""
    pass


# -------------------------
# 2) EventBus: подписка и публикация
# -------------------------

E = TypeVar("E", bound=Event)
Handler = Callable[[E], None]


class EventBus:
    """
    Внутрипроцессный EventBus.

    subscribe(EventType, handler) — регистрирует обработчик.
    publish(event) — вызывает все обработчики, подписанные на тип event.
    """
    def __init__(self) -> None:
        self._handlers: DefaultDict[Type[Event], List[Callable[[Event], None]]] = defaultdict(list)

    def subscribe(self, event_type: Type[E], handler: Handler[E]) -> None:
        print(f"[bus] subscribe: {handler.__qualname__} to {event_type.__name__}")
        self._handlers[event_type].append(handler)  # просто добавили функцию в список

    def publish(self, event: Event) -> None:
        print(f"\n[bus] publish: {event.name} payload={event.payload}")
        handlers = self._handlers[type(event)]
        if not handlers:
            print("[bus] no handlers for this event type")
            return

        # Ключевой момент: НИКАКОГО мониторинга.
        # Мы прямо сейчас вызываем обработчики.
        for handler in handlers:
            print(f"[bus] -> call handler: {handler.__qualname__}")
            handler(event)


# -------------------------
# 3) Модуль Ticketing (заявки)
# -------------------------

class TicketingService:
    """
    Сервис заявок: хранит заявки (здесь — в памяти) и публикует события.

    В реальности вместо dict будет БД и репозитории,
    но логика событий остаётся такой же.
    """
    def __init__(self, bus: EventBus) -> None:
        self._bus = bus
        self._tickets: Dict[str, Dict[str, Any]] = {}  # "таблица заявок" для примера

    def create_ticket(self, ticket_type: str, address_id: str, created_by: str) -> str:
        ticket_id = f"T-{uuid4().hex[:8]}"
        now = datetime.now(timezone.utc)

        # 1) Создаём запись заявки (в реальном мире — INSERT в БД)
        self._tickets[ticket_id] = {
            "id": ticket_id,
            "type": ticket_type,
            "address_id": address_id,
            "created_by": created_by,
            "created_at": now.isoformat(),
        }
        print(f"\n[ticketing] created ticket record: {self._tickets[ticket_id]}")

        # 2) Публикуем факт: заявка создана
        event = TicketCreated(
            name="TicketCreated",
            occurred_at=now,
            payload={
                "ticket_id": ticket_id,
                "type": ticket_type,
                "address_id": address_id,
                "created_by": created_by,
            },
        )
        self._bus.publish(event)

        # 3) Возвращаем id (UI/оператору)
        return ticket_id

    def get_ticket(self, ticket_id: str) -> Dict[str, Any]:
        return self._tickets[ticket_id]


# -------------------------
# 4) Модуль Workflow (статусы)
# -------------------------

class WorkflowService:
    """
    Workflow не вызывает Ticketing напрямую.
    Он подписан на события и поддерживает свои данные (статусы).
    """
    def __init__(self) -> None:
        self._status: Dict[str, str] = {}  # "таблица статусов" (упрощённо)

    def on_ticket_created(self, event: TicketCreated) -> None:
        ticket_id = event.payload["ticket_id"]

        # Реакция на событие:
        # ставим начальный статус
        self._status[ticket_id] = "NEW"
        print(f"[workflow] set status: {ticket_id} -> NEW")

    def get_status(self, ticket_id: str) -> str:
        return self._status.get(ticket_id, "UNKNOWN")


# -------------------------
# 5) Модуль Notifications (уведомления)
# -------------------------

class NotificationsService:
    """
    Notifications тоже ничего не "мониторит".
    Он просто подписан на события и реагирует при publish().
    """
    def on_ticket_created(self, event: TicketCreated) -> None:
        ticket_id = event.payload["ticket_id"]
        address_id = event.payload["address_id"]
        # Здесь был бы вызов telegram/email провайдера.
        print(f"[notify] send message: ticket {ticket_id} created for address {address_id}")


# -------------------------
# 6) Демонстрация выполнения "по шагам"
# -------------------------

def main() -> None:
    # Создаём общий bus (в модульном монолите он один на приложение)
    bus = EventBus()

    # Создаём модули
    ticketing = TicketingService(bus)
    workflow = WorkflowService()
    notifications = NotificationsService()

    # Подписки делаются при старте приложения
    bus.subscribe(TicketCreated, workflow.on_ticket_created)
    bus.subscribe(TicketCreated, notifications.on_ticket_created)

    # Оператор создаёт заявку:
    # 1) ticketing создаёт запись
    # 2) ticketing publish(TicketCreated)
    # 3) bus вызывает workflow.on_ticket_created
    # 4) bus вызывает notifications.on_ticket_created
    ticket_id = ticketing.create_ticket(
        ticket_type="CONNECTION",
        address_id="A-77",
        created_by="OP-12",
    )

    # Проверим результат
    print("\n--- итоговое состояние ---")
    print("[ticketing] ticket:", ticketing.get_ticket(ticket_id))
    print("[workflow]  status:", workflow.get_status(ticket_id))


if __name__ == "__main__":
    main()
