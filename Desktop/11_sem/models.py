# models.py

import re
from datetime import datetime

class Note:
    def __init__(self, id: int, title: str, content: str, created_at=None, updated_at=None):
        self.id = id
        self.title = title
        self.content = content
        self.created_at = created_at or datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.updated_at = updated_at or self.created_at

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }

    @staticmethod
    def from_dict(data: dict):
        return Note(
            id=data["id"],
            title=data["title"],
            content=data["content"],
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at")
        )

class Task:
    def __init__(self, id: int, title: str, description: str, due_date: str, priority: str, completed=False):
        # Проверка формата даты (ДД-ММ-ГГГГ)
        if not re.match(r"\d{2}-\d{2}-\d{4}", due_date):
            raise ValueError("Неверный формат даты, используйте ДД-ММ-ГГГГ")
        if priority not in ["Высокий", "Средний", "Низкий"]:
            raise ValueError("Приоритет должен быть 'Высокий', 'Средний' или 'Низкий'")
        self.id = id
        self.title = title
        self.description = description
        self.due_date = due_date
        self.priority = priority
        self.completed = completed

    def mark_completed(self):
        self.completed = True

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "priority": self.priority,
            "completed": self.completed
        }

    @staticmethod
    def from_dict(data: dict):
        return Task(
            id=data["id"],
            title=data["title"],
            description=data["description"],
            due_date=data["due_date"],
            priority=data["priority"],
            completed=data.get("completed", False)
        )

class FinanceRecord:
    def __init__(self, id: int, date: str, amount: float, category: str, description: str):
        # Проверка формата даты (ДД-ММ-ГГГГ)
        if not re.match(r"\d{2}-\d{2}-\d{4}", date):
            raise ValueError("Неверный формат даты, используйте ДД-ММ-ГГГГ")
        self.id = id
        self.date = date
        self.amount = amount
        self.category = category
        self.description = description

    def to_dict(self):
        return {
            "id": self.id,
            "date": self.date,
            "amount": self.amount,
            "category": self.category,
            "description": self.description
        }

    @staticmethod
    def from_dict(data: dict):
        return FinanceRecord(
            id=data["id"],
            date=data["date"],
            amount=data["amount"],
            category=data["category"],
            description=data["description"]
        )

class Contact:
    def __init__(self, id: int, name: str, phone: str, email: str):
        self.id = id
        self.name = name
        self.phone = phone
        self.email = email

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email
        }

    @staticmethod
    def from_dict(data: dict):
        return Contact(
            id=data["id"],
            name=data["name"],
            phone=data["phone"],
            email=data["email"]
        )
