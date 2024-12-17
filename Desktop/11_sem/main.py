# main.py

from managers import NotesManager, TasksManager, FinanceManager, ContactsManager
from calculator import calculator
import sys

def main_menu():
    notes_manager = NotesManager()
    tasks_manager = TasksManager()
    finance_manager = FinanceManager()
    contacts_manager = ContactsManager()

    while True:
        print("\nДобро пожаловать в Персональный помощник!")
        print("Выберите действие:")
        print("1. Управление заметками")
        print("2. Управление задачами")
        print("3. Управление контактами")
        print("4. Управление финансовыми записями")
        print("5. Калькулятор")
        print("6. Выход")

        choice = input("Введите номер действия: ")

        if choice == '1':
            notes_menu(notes_manager)
        elif choice == '2':
            tasks_menu(tasks_manager)
        elif choice == '3':
            contacts_menu(contacts_manager)
        elif choice == '4':
            finance_menu(finance_manager)
        elif choice == '5':
            calculator()
        elif choice == '6':
            print("До свидания!")
            sys.exit()
        else:
            print("Неверный выбор. Пожалуйста, попробуйте снова.")

def notes_menu(manager):
    while True:
        print("\nУправление заметками:")
        print("1. Добавить заметку")
        print("2. Редактировать заметку")
        print("3. Удалить заметку")
        print("4. Просмотреть все заметки")
        print("5. Импорт заметок из CSV")
        print("6. Экспорт заметок в CSV")
        print("7. Назад")

        choice = input("Выберите действие: ")

        if choice == '1':
            try:
                title = input("Введите заголовок заметки: ").strip()
                if not title:
                    raise ValueError("Заголовок не может быть пустым.")
                content = input("Введите содержимое заметки: ").strip()
                manager.add_note(title, content)
                print("Заметка добавлена.")
            except ValueError as ve:
                print(f"Ошибка: {ve}")
            except Exception as e:
                print(f"Неизвестная ошибка: {e}")
        elif choice == '2':
            try:
                note_id = int(input("Введите ID заметки для редактирования: "))
                new_title = input("Введите новый заголовок (оставьте пустым для сохранения текущего): ").strip()
                new_content = input("Введите новое содержимое (оставьте пустым для сохранения текущего): ").strip()
                manager.edit_note(note_id, new_title or None, new_content or None)
                print("Заметка обновлена.")
            except ValueError:
                print("Некорректный ввод. ID должно быть числом.")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '3':
            try:
                note_id = int(input("Введите ID заметки для удаления: "))
                manager.delete_note(note_id)
                print("Заметка удалена.")
            except ValueError:
                print("Некорректный ввод. ID должно быть числом.")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '4':
            notes = manager.list_notes()
            if not notes:
                print("Заметок нет.")
            else:
                for note in notes:
                    print(f"ID: {note.id}, Title: {note.title}, Created At: {note.created_at}, Updated At: {note.updated_at}")
        elif choice == '5':
            filename = input("Введите название CSV файла для импорта: ").strip()
            try:
                manager.import_csv(filename)
                print("Импорт завершён.")
            except FileNotFoundError as fnf:
                print(f"Ошибка: {fnf}")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '6':
            filename = input("Введите название CSV файла для экспорта: ").strip()
            try:
                manager.export_csv(filename)
                print("Экспорт завершён.")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '7':
            break
        else:
            print("Неверный выбор. Пожалуйста, попробуйте снова.")

def tasks_menu(manager):
    while True:
        print("\nУправление задачами:")
        print("1. Добавить задачу")
        print("2. Отметить задачу как выполненную")
        print("3. Редактировать задачу")
        print("4. Удалить задачу")
        print("5. Просмотреть все задачи")
        print("6. Импорт задач из CSV")
        print("7. Экспорт задач в CSV")
        print("8. Назад")

        choice = input("Выберите действие: ")

        if choice == '1':
            try:
                title = input("Введите название задачи: ").strip()
                if not title:
                    raise ValueError("Название задачи не может быть пустым.")
                description = input("Введите описание задачи: ").strip()
                if not description:
                    raise ValueError("Описание задачи не может быть пустым.")
                due_date = input("Введите срок выполнения (ДД-ММ-ГГГГ): ").strip()
                priority = input("Введите приоритет (Высокий, Средний, Низкий): ").strip().capitalize()
                manager.add_task(title, description, due_date, priority)
                print("Задача успешно добавлена!")
            except ValueError as ve:
                print(f"Ошибка: {ve}")
            except Exception as e:
                print(f"Неизвестная ошибка: {e}")
        elif choice == '2':
            try:
                task_id = int(input("Введите ID задачи для отметки как выполненной: "))
                manager.complete_task(task_id)
                print("Задача отмечена как выполненная.")
            except ValueError:
                print("Некорректный ввод. ID должно быть числом.")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '3':
            try:
                task_id = int(input("Введите ID задачи для редактирования: "))
                new_title = input("Введите новое название (оставьте пустым для сохранения текущего): ").strip()
                new_description = input("Введите новое описание (оставьте пустым для сохранения текущего): ").strip()
                new_due_date = input("Введите новый срок выполнения (ДД-ММ-ГГГГ) (оставьте пустым для сохранения текущего): ").strip()
                new_priority = input("Введите новый приоритет (Высокий, Средний, Низкий) (оставьте пустым для сохранения текущего): ").strip().capitalize()
                manager.edit_task(task_id, new_title or None, new_description or None, new_due_date or None, new_priority or None)
                print("Задача обновлена.")
            except ValueError:
                print("Некорректный ввод. ID должно быть числом.")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '4':
            try:
                task_id = int(input("Введите ID задачи для удаления: "))
                manager.delete_task(task_id)
                print("Задача удалена.")
            except ValueError:
                print("Некорректный ввод. ID должно быть числом.")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '5':
            tasks = manager.list_tasks()
            if not tasks:
                print("Задач нет.")
            else:
                for task in tasks:
                    status = "Выполнена" if task.completed else "Не выполнена"
                    print(f"ID: {task.id}, Название: {task.title}, Описание: {task.description}, Срок: {task.due_date}, Приоритет: {task.priority}, Статус: {status}")
        elif choice == '6':
            filename = input("Введите название CSV файла для импорта: ").strip()
            try:
                manager.import_csv(filename)
                print("Импорт завершён.")
            except FileNotFoundError as fnf:
                print(f"Ошибка: {fnf}")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '7':
            filename = input("Введите название CSV файла для экспорта: ").strip()
            try:
                manager.export_csv(filename)
                print("Экспорт завершён.")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '8':
            break
        else:
            print("Неверный выбор. Пожалуйста, попробуйте снова.")

def contacts_menu(manager):
    while True:
        print("\nУправление контактами:")
        print("1. Добавить контакт")
        print("2. Поиск контакта")
        print("3. Редактировать контакт")
        print("4. Удалить контакт")
        print("5. Просмотреть все контакты")
        print("6. Импорт контактов из CSV")
        print("7. Экспорт контактов в CSV")
        print("8. Назад")

        choice = input("Выберите действие: ")

        if choice == '1':
            try:
                name = input("Введите имя контакта: ").strip()
                if not name:
                    raise ValueError("Имя контакта не может быть пустым.")
                phone = input("Введите номер телефона: ").strip()
                email = input("Введите адрес электронной почты: ").strip()
                manager.add_contact(name, phone, email)
                print("Контакт добавлен.")
            except ValueError as ve:
                print(f"Ошибка: {ve}")
            except Exception as e:
                print(f"Неизвестная ошибка: {e}")
        elif choice == '2':
            keyword = input("Введите имя или номер телефона для поиска: ").strip()
            results = manager.search_contact(keyword)
            if not results:
                print("Контакты не найдены.")
            else:
                for contact in results:
                    print(f"ID: {contact.id}, Name: {contact.name}, Phone: {contact.phone}, Email: {contact.email}")
        elif choice == '3':
            try:
                contact_id = int(input("Введите ID контакта для редактирования: "))
                new_name = input("Введите новое имя (оставьте пустым для сохранения текущего): ").strip()
                new_phone = input("Введите новый номер телефона (оставьте пустым для сохранения текущего): ").strip()
                new_email = input("Введите новый email (оставьте пустым для сохранения текущего): ").strip()
                manager.edit_contact(contact_id, new_name or None, new_phone or None, new_email or None)
                print("Контакт обновлён.")
            except ValueError:
                print("Некорректный ввод. ID должно быть числом.")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '4':
            try:
                contact_id = int(input("Введите ID контакта для удаления: "))
                manager.delete_contact(contact_id)
                print("Контакт удалён.")
            except ValueError:
                print("Некорректный ввод. ID должно быть числом.")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '5':
            contacts = manager.list_contacts()
            if not contacts:
                print("Контактов нет.")
            else:
                for contact in contacts:
                    print(f"ID: {contact.id}, Name: {contact.name}, Phone: {contact.phone}, Email: {contact.email}")
        elif choice == '6':
            filename = input("Введите название CSV файла для импорта: ").strip()
            try:
                manager.import_csv(filename)
                print("Импорт завершён.")
            except FileNotFoundError as fnf:
                print(f"Ошибка: {fnf}")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '7':
            filename = input("Введите название CSV файла для экспорта: ").strip()
            try:
                manager.export_csv(filename)
                print("Экспорт завершён.")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '8':
            break
        else:
            print("Неверный выбор. Пожалуйста, попробуйте снова.")

def finance_menu(manager):
    while True:
        print("\nУправление финансовыми записями:")
        print("1. Добавить финансовую запись")
        print("2. Просмотреть все записи")
        print("3. Фильтровать записи")
        print("4. Генерировать отчёт")
        print("5. Импорт финансовых записей из CSV")
        print("6. Экспорт финансовых записей в CSV")
        print("7. Назад")

        choice = input("Выберите действие: ")

        if choice == '1':
            try:
                date = input("Введите дату операции (ДД-ММ-ГГГГ): ").strip()
                amount = float(input("Введите сумму операции: ").strip())
                category = input("Введите категорию операции: ").strip()
                description = input("Введите описание операции: ").strip()
                manager.add_record(date, amount, category, description)
                print("Финансовая запись добавлена.")
            except ValueError as ve:
                print(f"Ошибка: {ve}")
            except Exception as e:
                print(f"Неизвестная ошибка: {e}")
        elif choice == '2':
            records = manager.list_records()
            if not records:
                print("Финансовых записей нет.")
            else:
                for rec in records:
                    print(f"ID: {rec.id}, Date: {rec.date}, Amount: {rec.amount}, Category: {rec.category}, Description: {rec.description}")
        elif choice == '3':
            try:
                filter_type = input("Фильтровать по (1 - Дата, 2 - Категория): ").strip()
                if filter_type == '1':
                    date = input("Введите дату для фильтрации (ДД-ММ-ГГГГ): ").strip()
                    filtered = manager.filter_records_by_date(date)
                elif filter_type == '2':
                    category = input("Введите категорию для фильтрации: ").strip()
                    filtered = manager.filter_records_by_category(category)
                else:
                    print("Неверный выбор.")
                    continue
                if not filtered:
                    print("Нет записей, соответствующих фильтру.")
                else:
                    for rec in filtered:
                        print(f"ID: {rec.id}, Date: {rec.date}, Amount: {rec.amount}, Category: {rec.category}, Description: {rec.description}")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '4':
            try:
                manager.generate_report()
            except Exception as e:
                print(f"Ошибка при генерации отчёта: {e}")
        elif choice == '5':
            filename = input("Введите название CSV файла для импорта: ").strip()
            try:
                manager.import_csv(filename)
                print("Импорт завершён.")
            except FileNotFoundError as fnf:
                print(f"Ошибка: {fnf}")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '6':
            filename = input("Введите название CSV файла для экспорта: ").strip()
            try:
                manager.export_csv(filename)
                print("Экспорт завершён.")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == '7':
            break
        else:
            print("Неверный выбор. Пожалуйста, попробуйте снова.")

if __name__ == "__main__":
    main_menu()
