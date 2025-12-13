from collections import defaultdict


class Book:
    """Базовый класс книги с основными атрибутами"""
    def __init__(self, title: str, author: str, year: int, genre: str, isbn: str):
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.isbn = isbn
    
    def __repr__(self):
        return f"Книга: '{self.title}', '{self.author}', {self.year})"
    
    def __eq__(self, other):
        """Атрибут сравнения книг"""
        return self.isbn == other.isbn if isinstance(other, Book) else False
    
    def __hash__(self) -> int:
        """Хэш для использования в словарях"""
        return hash(self.isbn)
    


class BookCollection:
    """Пользовательская список-коллекция для хранения книг"""
    def __init__(self, books=None):
        self._books = list(books) if books else []
    
    def __len__(self):
        return len(self._books)
    
    def __getitem__(self, key) -> "Book | BookCollection":
        if isinstance(key, int):
            return self._books[key]
        elif isinstance(key, slice):
            return BookCollection(self._books[key])
        else:  
            print("[ERROR] Ошибка не тот тип данных параметра key")
            raise TypeError(f"Ошибка не тот тип данных: {type(key)}")
    
    def __iter__(self):
        return iter(self._books)
    
    def __contains__(self, book):
        return book in self._books
    
    def __repr__(self) -> str:
        books_repr = ', '.join(repr(book) for book in self._books[:3])
        if len(self._books) > 3:
            books_repr += f", ... (+{len(self._books) - 3} more)"
        return f"Коллекция книг [{books_repr}] "
    
    def __str__(self) -> str:
        return f"Колллекция книг составляет {len(self)}"
    
    def add_book(self, book: Book):
        if not isinstance(book, Book):
            print(f"[ERROR] Попытка добавить не книгу, а {type(book).__name__}")
            raise TypeError(f"Ожидается Book, получен {type(book).__name__}")
        self._books.append(book)

    def remove_book(self, book: Book):
        try:
            self._books.remove(book)
        except ValueError:
            print(f"Книга {book} не найдена в коллекции")

    def count(self, book: 'Book') -> int:
        """Подсчет количества вхождений книги в коллекции"""
        return self._books.count(book)
    




class IndexDict:
    """Пользовательская словарная коллекция для индексации книг"""
    def __init__(self):
        self._isbn_index: dict[str, Book] = {}  # ISBN -> Book
        self._author_index = defaultdict(lambda: BookCollection())  # Автор -> BookCollection
        self._year_index = defaultdict(lambda: BookCollection())  # Год -> BookCollection
        self._genre_index = defaultdict(lambda: BookCollection())  # Жанр -> BookCollection
    
    def __len__(self):
        return len(self._isbn_index)
    
    def __getitem__(self, key):
        # Разные варианты доступа
        if isinstance(key, str) and key.startswith("ISBN:"):
            isbn = key[5:]
            return self._isbn_index.get(isbn)
        elif isinstance(key, tuple) and len(key) == 2:
            if key[0] == "author":
                return self._author_index.get(key[1], BookCollection())
            elif key[0] == "year":
                return self._year_index.get(key[1], BookCollection())
            elif key[0] == "genre":
                return self._genre_index.get(key[1], BookCollection())
        raise KeyError(f"Invalid key: {key}")
    
    def __setitem__(self, key, book: Book):
        # Добавление в индексы
        if key == "add_book":
            self.add_book(book)
    
    def __iter__(self):
        return iter(self._isbn_index.values())
    
    def __contains__(self, isbn):
        return isbn in self._isbn_index
    
    # Основные методы для работы с индексами
    def add_book(self, book: Book):
        """Добавить книгу во все индексы"""
        # ISBN индекс (уникальный)
        if book.isbn in self._isbn_index:
            # Обработка дублей ISBN
            existing = self._isbn_index[book.isbn]
            # Логирование дублей вынесено в simulation.py
        self._isbn_index[book.isbn] = book
        # Добавляем в индексы по году, автору и жанру
        self._year_index[book.year].add_book(book)
        self._author_index[book.author].add_book(book)
        self._genre_index[book.genre].add_book(book)
    
    
    def remove_book(self, book: Book):
        """Удалить книгу из всех индексов"""
        # ISBN индекс
        if book.isbn in self._isbn_index:
            del self._isbn_index[book.isbn]
        
        # Авторский индекс
        if book.author in self._author_index:
            self._author_index[book.author].remove_book(book)
            if len(self._author_index[book.author]) == 0:
                del self._author_index[book.author]
        
        # Годовой индекс
        if book.year in self._year_index:
            self._year_index[book.year].remove_book(book)
            if len(self._year_index[book.year]) == 0:
                del self._year_index[book.year]
        
        # Жанровый индекс
        if book.genre in self._genre_index:
            self._genre_index[book.genre].remove_book(book)
            if len(self._genre_index[book.genre]) == 0:
                del self._genre_index[book.genre]


class Library:
    """Основной класс библиотеки"""
    def __init__(self):
        self.books = BookCollection()
        self.index = IndexDict()
    
    def add_book(self, book: Book):
        """Добавить книгу в библиотеку"""
        self.books.add_book(book)
        self.index.add_book(book)
        # Логирование вынесено в simulation.py для единообразия
    
    def remove_book(self, book: Book):
        """Удалить книгу из библиотеки"""
        if book in self.books:
            self.books.remove_book(book)
            self.index.remove_book(book)
            # Логирование вынесено в simulation.py для единообразия
            return True
        return False
    
    def search_by_author(self, author: str):
        """Поиск книг по автору"""
        result = self.index[("author", author)]
        # Если результат уже BookCollection, возвращаем его, иначе создаем новый
        if isinstance(result, BookCollection):
            return result
        return BookCollection(result)
    
    def search_by_year(self, year: int):
        """Поиск книг по году"""
        result = self.index[("year", year)]
        if isinstance(result, BookCollection):
            return result
        return BookCollection(result)
    
    def search_by_genre(self, genre: str):
        """Поиск книг по жанру"""
        result = self.index[("genre", genre)]
        if isinstance(result, BookCollection):
            return result
        return BookCollection(result)
    
    def get_book_by_isbn(self, isbn: str):
        """Получить книгу по ISBN"""
        return self.index[f"ISBN:{isbn}"]
    
    def __contains__(self, book):
        return book in self.books
    
    def __len__(self):
        return len(self.books)
    
    def __repr__(self):
        return f"Library({len(self.books)} books, {len(self.index)} indexed)"
    



class DigitalBook(Book):
    """Производный класс для цифровых книг"""
    def __init__(self, title: str, author: str, year: int, genre: str, isbn: str, 
                 file_size: int, format: str = "PDF"):
        super().__init__(title, author, year, genre, isbn)
        self.file_size = file_size  # в MB
        self.format = format
    
    def __repr__(self):
        return f"DigitalBook('{self.title}', {self.file_size}MB, {self.format})"
    
    # Переопределяем метод или добавляем новый
    def download_time(self, speed_mbps: float):
        """Расчет времени загрузки"""
        return (self.file_size * 8) / speed_mbps


class RareBook(Book):
    """Производный класс для редких книг"""
    def __init__(self, title: str, author: str, year: int, genre: str, isbn: str, 
                 condition: str, estimated_value: float):
        super().__init__(title, author, year, genre, isbn)
        self.condition = condition  # "excellent", "good", "fair", "poor"
        self.estimated_value = estimated_value
    
    def __repr__(self):
        return f"Редкая книга '{self.title}', {self.condition}, ${self.estimated_value}"
    
    # Магический метод для предметной области
    def __add__(self, other):
        """Сложение стоимости двух редких книг"""
        if isinstance(other, RareBook):
            return self.estimated_value + other.estimated_value
        return self.estimated_value + other

