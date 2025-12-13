import random
from datetime import datetime
from src.classes import Book, Library, DigitalBook, RareBook


def log_message(level: str, message: str) -> None:
    """Форматированный вывод лога с временной меткой"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] [{level:8s}] {message}")


def run_simulation(steps: int = 20, seed: int | None = None) -> None:
    """
    Запуск псевдослучайной симуляции библиотеки
    
    Args:
        steps: Количество шагов симуляции
        seed: Seed для генератора случайных чисел
    """
    if seed is not None:
        random.seed(seed)
        log_message("SIM", f"Начало симуляции с seed={seed}, steps={steps}")
    else:
        log_message("SIM", f"Начало симуляции со случайным seed, steps={steps}")
    
    # Инициализация библиотеки
    library = Library()
    
    # Предопределенные данные для симуляции
    sample_books = [
        Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-699-12014-7"),
        Book("Преступление и наказание", "Федор Достоевский", 1866, "Роман", "978-5-17-080115-5"),
        DigitalBook("1984", "Джордж Оруэлл", 1949, "Антиутопия", "978-5-04-103500-9", 2.5),
        RareBook("Гарри Поттер и философский камень", "Дж.К. Роулинг", 1997, "Фэнтези", 
                "978-5-389-07435-4", "excellent", 5000),
        Book("Мастер и Маргарита", "Михаил Булгаков", 1967, "Роман", "978-5-699-30054-3"),
    ]
    
    # Список возможных событий
    events = [
        "add_random_book",
        "remove_random_book", 
        "search_by_author",
        "search_by_year",
        "search_by_genre",
        "try_get_nonexistent",
        "add_digital_book",
        "add_rare_book"
    ]
    
    # Статистика
    stats = {event: 0 for event in events}
    
    for step in range(1, steps + 1):
        log_message("STEP", f"{'='*60}")
        log_message("STEP", f"Шаг {step}/{steps}")
        
        # Выбор случайного события
        event = random.choice(events)
        stats[event] += 1
        log_message("EVENT", f"Выбрано событие: {event}")
        
        # Выполнение события
        if event == "add_random_book":
            # Добавление случайной книги из предопределенных
            if sample_books:
                book = random.choice(sample_books)
                library.add_book(book)
                log_message("SUCCESS", f"Добавлена случайная книга: '{book.title}'")
            else:
                log_message("WARNING", "Нет доступных книг для добавления")
        
        elif event == "remove_random_book":
            # Удаление случайной книги
            if len(library) > 0:
                idx = random.randint(0, len(library.books) - 1)
                book = library.books[idx]
                if library.remove_book(book):
                    log_message("SUCCESS", f"Удалена случайная книга: '{book.title}'")
                else:
                    log_message("ERROR", "Не удалось удалить книгу")
            else:
                log_message("WARNING", "Библиотека пуста, удаление невозможно")
        
        elif event == "search_by_author":
            # Поиск по случайному автору
            authors = ["Лев Толстой", "Федор Достоевский", "Джордж Оруэлл", 
                      "Дж.К. Роулинг", "Михаил Булгаков", "Антон Чехов"]
            author = random.choice(authors)
            result = library.search_by_author(author)
            log_message("SEARCH", f"Поиск по автору '{author}': найдено {len(result)} книг")
            if len(result) > 0:
                for book in result[:3]:  # Показываем первые 3
                    log_message("INFO", f"  - {book.title} ({book.year})")
        
        elif event == "search_by_year":
            # Поиск по случайному году
            years = [1869, 1866, 1949, 1997, 1967, 1880]
            year = random.choice(years)
            result = library.search_by_year(year)
            log_message("SEARCH", f"Поиск по году {year}: найдено {len(result)} книг")
            if len(result) > 0:
                for book in result[:3]:  # Показываем первые 3
                    log_message("INFO", f"  - {book.title} ({book.author})")
        
        elif event == "search_by_genre":
            # Поиск по случайному жанру
            genres = ["Роман", "Антиутопия", "Фэнтези", "Драма", "Научная фантастика"]
            genre = random.choice(genres)
            result = library.search_by_genre(genre)
            log_message("SEARCH", f"Поиск по жанру '{genre}': найдено {len(result)} книг")
            if len(result) > 0:
                for book in result[:3]:  # Показываем первые 3
                    log_message("INFO", f"  - {book.title} ({book.author})")
        
        elif event == "try_get_nonexistent":
            # Попытка получить несуществующую книгу
            fake_isbn = "000-0-00-000000-0"
            book = library.get_book_by_isbn(fake_isbn)
            if book is None:
                log_message("WARNING", f"Попытка получить книгу с ISBN {fake_isbn}: не найдено")
            else:
                log_message("ERROR", f"Книга с ISBN {fake_isbn} найдена (неожиданно!)")
        
        elif event == "add_digital_book":
            # Добавление цифровой книги
            digital = DigitalBook(
                f"Цифровая книга {step}",
                f"Автор {random.randint(1, 100)}",
                random.randint(2000, 2023),
                random.choice(["Фэнтези", "Научная", "Техническая"]),
                f"DIG-{step:03d}",
                random.uniform(1.0, 10.0),
                random.choice(["PDF", "EPUB", "MOBI"])
            )
            library.add_book(digital)
            log_message("SUCCESS", f"Добавлена цифровая книга: '{digital.title}' ({digital.format}, {digital.file_size}MB)")
        
        elif event == "add_rare_book":
            # Добавление редкой книги
            rare = RareBook(
                f"Редкая книга {step}",
                f"Известный автор",
                random.randint(1800, 1950),
                "Редкая",
                f"RARE-{step:03d}",
                random.choice(["excellent", "good", "fair"]),
                random.uniform(1000, 10000)
            )
            library.add_book(rare)
            log_message("SUCCESS", f"Добавлена редкая книга: '{rare.title}' (состояние: {rare.condition}, стоимость: ${rare.estimated_value:.2f})")
    
    # Вывод итогов
    log_message("SIM", "="*60)
    log_message("SIM", "Итоги симуляции")
    log_message("SIM", "="*60)
    log_message("INFO", f"Всего книг в библиотеке: {len(library)}")
    log_message("INFO", f"Проиндексировано по ISBN: {len(library.index)}")
    
    log_message("STATS", "Статистика событий:")
    for event, count in sorted(stats.items(), key=lambda x: x[1], reverse=True):
        percentage = (count / steps) * 100
        log_message("STATS", f"  {event:25s}: {count:3d} раз ({percentage:5.1f}%)")
    
    # Демонстрация работы с коллекциями
    log_message("DEMO", "Демонстрация коллекций:")
    if len(library.books) > 0:
        log_message("DEMO", f"Первая книга: {library.books[0]}")
        slice_books = list(library.books[0:2])
        log_message("DEMO", f"Книги в срезе [0:2]: {len(slice_books)} книг")
        log_message("DEMO", "Итерация по книгам (первые 3):")
        for i, book in enumerate(library.books):
            if i >= 3:
                break
            log_message("DEMO", f"  [{i+1}] {book}")
    
    log_message("SIM", "="*60)
    log_message("SIM", "Симуляция завершена")