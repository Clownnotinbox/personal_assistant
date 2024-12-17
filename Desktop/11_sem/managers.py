# managers.py

import json
import csv
import os
from models import Note, Task, FinanceRecord, Contact
from utils import generate_id
from datetime import datetime

class BaseManager:
    def load_json(self, filepath):
        if not os.path.exists(filepath):
            return []
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def save_json(self, filepath, data):
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

class NotesManager(BaseManager):
    def __init__(self, filename="data/notes.json"):
        self.filename = filename
        self.notes = [Note.from_dict(d) for d in self.load_json(self.filename)]
        self.next_id = self._get_next_id()

    def _get_next_id(self):
        if not self.notes:
            return 1
        return max(note.id for note in self.notes) + 1

    def add_note(self, title, content):
        note = Note(generate_id(self.notes), title, content)
        self.notes.append(note)
        self._save()

    def edit_note(self, note_id, new_title=None, new_content=None):
        for note in self.notes:
            if note.id == note_id:
                if new_title:
                    note.title = new_title
                if new_content:
                    note.content = new_content
                note.updated_at = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                self._save()
                return
        raise ValueError("Заметка не найдена.")

    def delete_note(self, note_id):
        initial_length = len(self.notes)
        self.notes = [n for n in self.notes if n.id != note_id]
        if len(self.notes) == initial_length:
            raise ValueError("Заметка не найдена.")
        self._save()

    def list_notes(self):
        return self.notes

    def export_csv(self, csv_filename="data/notes_export.csv"):
        with open(csv_filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["id", "title", "content", "created_at", "updated_at"])
            for note in self.notes:
                writer.writerow([note.id, note.title, note.content, note.created_at, note.updated_at])

    def import_csv(self, csv_filename):
        if not os.path.exists(csv_filename):
            raise FileNotFoundError("Файл не найден.")
        with open(csv_filename, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    note_id = int(row.get("id", self.next_id))
                    title = row["title"]
                    content = row["content"]
                    created_at = row.get("created_at", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
                    updated_at = row.get("updated_at", created_at)
                    if any(n.id == note_id for n in self.notes):
                        continue  # Пропустить, если ID уже существует
                    note = Note(note_id, title, content, created_at, updated_at)
                    self.notes.append(note)
                    self.next_id = max(self.next_id, note_id + 1)
                except Exception as e:
                    print(f"Ошибка при импорте заметки: {e}")
        self._save()

    def _save(self):
        self.save_json(self.filename, [n.to_dict() for n in self.notes])

class TasksManager(BaseManager):
    def __init__(self, filename="data/tasks.json"):
        self.filename = filename
        self.tasks = [Task.from_dict(d) for d in self.load_json(self.filename)]
        self.next_id = self._get_next_id()

    def _get_next_id(self):
        if not self.tasks:
            return 1
        return max(task.id for task in self.tasks) + 1

    def add_task(self, title, description, due_date, priority):
        task = Task(generate_id(self.tasks), title, description, due_date, priority)
        self.tasks.append(task)
        self._save()

    def complete_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                task.completed = True
                self._save()
                return
        raise ValueError("Задача не найдена.")

    def edit_task(self, task_id, new_title=None, new_description=None, new_due_date=None, new_priority=None):
        for task in self.tasks:
            if task.id == task_id:
                if new_title:
                    task.title = new_title
                if new_description:
                    task.description = new_description
                if new_due_date:
                    task.due_date = new_due_date
                if new_priority:
                    if new_priority not in ["Высокий", "Средний", "Низкий"]:
                        raise ValueError("Неверный приоритет. Используйте 'Высокий', 'Средний' или 'Низкий'.")
                    task.priority = new_priority
                self._save()
                return
        raise ValueError("Задача не найдена.")

    def delete_task(self, task_id):
        initial_length = len(self.tasks)
        self.tasks = [t for t in self.tasks if t.id != task_id]
        if len(self.tasks) == initial_length:
            raise ValueError("Задача не найдена.")
        self._save()

    def list_tasks(self):
        return self.tasks

    def export_csv(self, csv_filename="data/tasks_export.csv"):
        with open(csv_filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["id", "title", "description", "due_date", "priority", "completed"])
            for task in self.tasks:
                writer.writerow([task.id, task.title, task.description, task.due_date, task.priority, task.completed])

    def import_csv(self, csv_filename):
        if not os.path.exists(csv_filename):
            raise FileNotFoundError("Файл не найден.")
        with open(csv_filename, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    task_id = int(row.get("id", self.next_id))
                    title = row["title"]
                    description = row["description"]
                    due_date = row["due_date"]
                    priority = row["priority"].capitalize()
                    completed = row.get("completed", "False").lower() == "true"
                    if any(t.id == task_id for t in self.tasks):
                        continue  # Пропустить, если ID уже существует
                    task = Task(task_id, title, description, due_date, priority, completed)
                    self.tasks.append(task)
                    self.next_id = max(self.next_id, task_id + 1)
                except Exception as e:
                    print(f"Ошибка при импорте задачи: {e}")
        self._save()

    def _save(self):
        self.save_json(self.filename, [t.to_dict() for t in self.tasks])

class FinanceManager(BaseManager):
    def __init__(self, filename="data/finance.json"):
        self.filename = filename
        self.records = [FinanceRecord.from_dict(d) for d in self.load_json(self.filename)]
        self.next_id = self._get_next_id()

    def _get_next_id(self):
        if not self.records:
            return 1
        return max(rec.id for rec in self.records) + 1

    def add_record(self, date, amount, category, description):
        record = FinanceRecord(generate_id(self.records), date, amount, category, description)
        self.records.append(record)
        self._save()

    def list_records(self):
        return self.records

    def filter_records_by_date(self, date):
        return [rec for rec in self.records if rec.date == date]

    def filter_records_by_category(self, category):
        return [rec for rec in self.records if rec.category.lower() == category.lower()]

    def generate_report(self):
        total = sum(rec.amount for rec in self.records)
        print(f"\n--- Финансовый отчёт ---")
        print(f"Общий баланс: {total}")
        categories = {}
        for rec in self.records:
            categories.setdefault(rec.category, 0)
            categories[rec.category] += rec.amount
        print("\nБаланс по категориям:")
        for cat, amt in categories.items():
            print(f"{cat}: {amt}")
        # Сохранение отчёта в CSV
        report_filename = "data/finance_report.csv"
        with open(report_filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Amount", "Category", "Description"])
            for rec in self.records:
                writer.writerow([rec.date, rec.amount, rec.category, rec.description])
        print(f"\nОтчёт сохранён в {report_filename}")

    def export_csv(self, csv_filename="data/finance_export.csv"):
        with open(csv_filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["id", "date", "amount", "category", "description"])
            for rec in self.records:
                writer.writerow([rec.id, rec.date, rec.amount, rec.category, rec.description])

    def import_csv(self, csv_filename):
        if not os.path.exists(csv_filename):
            raise FileNotFoundError("Файл не найден.")
        with open(csv_filename, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    record_id = int(row.get("id", self.next_id))
                    date = row["date"]
                    amount = float(row["amount"])
                    category = row["category"]
                    description = row["description"]
                    if any(r.id == record_id for r in self.records):
                        continue  # Пропустить, если ID уже существует
                    record = FinanceRecord(record_id, date, amount, category, description)
                    self.records.append(record)
                    self.next_id = max(self.next_id, record_id + 1)
                except Exception as e:
                    print(f"Ошибка при импорте финансовой записи: {e}")
        self._save()

    def _save(self):
        self.save_json(self.filename, [r.to_dict() for r in self.records])

class ContactsManager(BaseManager):
    def __init__(self, filename="data/contacts.json"):
        self.filename = filename
        self.contacts = [Contact.from_dict(d) for d in self.load_json(self.filename)]
        self.next_id = self._get_next_id()

    def _get_next_id(self):
        if not self.contacts:
            return 1
        return max(contact.id for contact in self.contacts) + 1

    def add_contact(self, name, phone, email):
        contact = Contact(generate_id(self.contacts), name, phone, email)
        self.contacts.append(contact)
        self._save()

    def search_contact(self, keyword):
        keyword_lower = keyword.lower()
        results = [c for c in self.contacts if keyword_lower in c.name.lower() or keyword in c.phone]
        return results

    def edit_contact(self, contact_id, new_name=None, new_phone=None, new_email=None):
        for contact in self.contacts:
            if contact.id == contact_id:
                if new_name:
                    contact.name = new_name
                if new_phone:
                    contact.phone = new_phone
                if new_email:
                    contact.email = new_email
                self._save()
                return
        raise ValueError("Контакт не найден.")

    def delete_contact(self, contact_id):
        initial_length = len(self.contacts)
        self.contacts = [c for c in self.contacts if c.id != contact_id]
        if len(self.contacts) == initial_length:
            raise ValueError("Контакт не найден.")
        self._save()

    def list_contacts(self):
        return self.contacts

    def export_csv(self, csv_filename="data/contacts_export.csv"):
        with open(csv_filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["id", "name", "phone", "email"])
            for contact in self.contacts:
                writer.writerow([contact.id, contact.name, contact.phone, contact.email])

    def import_csv(self, csv_filename):
        if not os.path.exists(csv_filename):
            raise FileNotFoundError("Файл не найден.")
        with open(csv_filename, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    contact_id = int(row.get("id", self.next_id))
                    name = row["name"]
                    phone = row["phone"]
                    email = row["email"]
                    if any(c.id == contact_id for c in self.contacts):
                        continue  # Пропустить, если ID уже существует
                    contact = Contact(contact_id, name, phone, email)
                    self.contacts.append(contact)
                    self.next_id = max(self.next_id, contact_id + 1)
                except Exception as e:
                    print(f"Ошибка при импорте контакта: {e}")
        self._save()

    def _save(self):
        self.save_json(self.filename, [c.to_dict() for c in self.contacts])
