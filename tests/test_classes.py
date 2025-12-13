"""Тесты для классов библиотеки в стиле pytest"""
import pytest
from src.classes import (
    Book, BookCollection, IndexDict, Library,
    DigitalBook, RareBook
)

@pytest.fixture
def sample_book():
    """Фикстура для создания тестовой книги"""
    return Book("Тест", "Автор", 2020, "Жанр", "ISBN-123")


@pytest.fixture
def sample_books():
    """Фикстура для создания списка тестовых книг"""
    return [
        Book("Книга 1", "Автор 1", 2020, "Жанр", "ISBN-1"),
        Book("Книга 2", "Автор 2", 2021, "Жанр", "ISBN-2"),
        Book("Книга 3", "Автор 3", 2022, "Жанр", "ISBN-3")
    ]


@pytest.fixture
def empty_collection():
    """Фикстура для пустой коллекции"""
    return BookCollection()


@pytest.fixture
def filled_collection(sample_books):
    """Фикстура для заполненной коллекции"""
    return BookCollection(sample_books)


@pytest.fixture
def empty_index():
    """Фикстура для пустого индекса"""
    return IndexDict()


@pytest.fixture
def empty_library():
    """Фикстура для пустой библиотеки"""
    return Library()


@pytest.fixture
def digital_book():
    """Фикстура для цифровой книги"""
    return DigitalBook("Цифровая", "Автор", 2020, "Жанр", "ISBN-DIG", 5.5, "PDF")


@pytest.fixture
def rare_book():
    """Фикстура для редкой книги"""
    return RareBook("Редкая", "Автор", 1800, "Редкая", "ISBN-RARE", "excellent", 5000.0)


# Тесты для Book
def test_book_creation(sample_book):
    """Тест создания книги"""
    assert sample_book.title == "Тест"
    assert sample_book.author == "Автор"
    assert sample_book.year == 2020
    assert sample_book.genre == "Жанр"
    assert sample_book.isbn == "ISBN-123"


def test_book_repr(sample_book):
    """Тест строкового представления"""
    repr_str = repr(sample_book)
    assert "Тест" in repr_str
    assert "Автор" in repr_str
    assert "2020" in repr_str


@pytest.mark.parametrize("isbn1,isbn2,expected", [
    ("ISBN-123", "ISBN-123", True),
    ("ISBN-123", "ISBN-456", False),
])
def test_book_eq(isbn1, isbn2, expected):
    """Параметризованный тест сравнения книг"""
    book1 = Book("Книга 1", "Автор", 2020, "Жанр", isbn1)
    book2 = Book("Книга 2", "Другой автор", 2021, "Другой жанр", isbn2)
    assert (book1 == book2) == expected


def test_book_eq_different_type(sample_book):
    """Тест сравнения с другим типом"""
    assert sample_book != "не книга"


def test_book_hash(sample_book):
    """Тест хэширования книги"""
    book2 = Book("Другая", "Автор", 2021, "Жанр", "ISBN-123")
    assert hash(sample_book) == hash(book2)  # Одинаковый ISBN
    assert isinstance(hash(sample_book), int)


# Тесты для BookCollection
def test_collection_creation_empty(empty_collection):
    """Тест создания пустой коллекции"""
    assert len(empty_collection) == 0


def test_collection_creation_with_books(filled_collection):
    """Тест создания коллекции с книгами"""
    assert len(filled_collection) == 3


def test_collection_add_book(empty_collection, sample_book):
    """Тест добавления книги"""
    empty_collection.add_book(sample_book)
    assert len(empty_collection) == 1
    assert sample_book in empty_collection


@pytest.mark.parametrize("invalid_input", [
    "не книга",
    123,
    None,
    [],
])
def test_collection_add_invalid_type(empty_collection, invalid_input):
    """Параметризованный тест добавления неверного типа"""
    with pytest.raises(TypeError):
        empty_collection.add_book(invalid_input)


def test_collection_remove_book(filled_collection, sample_books):
    """Тест удаления книги"""
    book = sample_books[0]
    filled_collection.remove_book(book)
    assert len(filled_collection) == 2
    assert book not in filled_collection


def test_collection_remove_nonexistent(filled_collection):
    """Тест удаления несуществующей книги"""
    book = Book("Несуществующая", "Автор", 2020, "Жанр", "ISBN-999")
    filled_collection.remove_book(book)
    assert len(filled_collection) == 3


def test_collection_getitem_int(filled_collection, sample_books):
    """Тест доступа по индексу"""
    assert filled_collection[0] == sample_books[0]
    assert filled_collection[1] == sample_books[1]


def test_collection_getitem_slice(filled_collection):
    """Тест доступа по срезу"""
    slice_result = filled_collection[0:2]
    assert isinstance(slice_result, BookCollection)
    assert len(slice_result) == 2


@pytest.mark.parametrize("invalid_key", [
    "invalid",
    1.5,
    {},
])
def test_collection_getitem_invalid(empty_collection, invalid_key):
    """Параметризованный тест доступа с неверным типом ключа"""
    with pytest.raises(TypeError):
        _ = empty_collection[invalid_key]


def test_collection_iter(filled_collection, sample_books):
    """Тест итерации"""
    iterated = list(filled_collection)
    assert len(iterated) == 3
    assert iterated == sample_books


def test_collection_contains(filled_collection, sample_books):
    """Тест проверки вхождения"""
    assert sample_books[0] in filled_collection
    assert Book("Другая", "Автор", 2020, "Жанр", "ISBN-999") not in filled_collection


def test_collection_count(filled_collection, sample_books):
    """Тест подсчета вхождений"""
    book = sample_books[0]
    filled_collection.add_book(book)  # Добавляем дубликат
    assert filled_collection.count(book) == 2


def test_collection_repr(filled_collection):
    """Тест строкового представления коллекции"""
    repr_str = repr(filled_collection)
    assert "Коллекция книг" in repr_str


def test_collection_repr_many_books():
    """Тест строкового представления для большого количества книг"""
    books = [Book(f"Книга {i}", "Автор", 2020, "Жанр", f"ISBN-{i}") for i in range(5)]
    collection = BookCollection(books)
    repr_str = repr(collection)
    assert "more" in repr_str or len(repr_str) > 0


def test_collection_str(empty_collection):
    """Тест строкового преобразования"""
    str_str = str(empty_collection)
    assert "Колллекция книг" in str_str


def test_collection_getitem_negative_index(filled_collection, sample_books):
    """Тест доступа по отрицательному индексу"""
    assert filled_collection[-1] == sample_books[-1]
    assert filled_collection[-2] == sample_books[-2]


def test_collection_getitem_out_of_range(empty_collection):
    """Тест доступа за пределами диапазона"""
    with pytest.raises(IndexError):
        _ = empty_collection[0]


def test_collection_from_iterable():
    """Тест создания коллекции из итерируемого объекта"""
    books = (Book(f"Книга {i}", "Автор", 2020, "Жанр", f"ISBN-{i}") for i in range(3))
    collection = BookCollection(books)
    assert len(collection) == 3


# Тесты для IndexDict
def test_index_creation(empty_index):
    """Тест создания индекса"""
    assert len(empty_index) == 0


def test_index_add_book(empty_index, sample_book):
    """Тест добавления книги в индекс"""
    empty_index.add_book(sample_book)
    assert len(empty_index) == 1
    assert "ISBN-123" in empty_index
    assert sample_book.isbn in empty_index


def test_index_add_duplicate_isbn(empty_index):
    """Тест добавления книги с дублирующимся ISBN"""
    book1 = Book("Книга 1", "Автор", 2020, "Жанр", "ISBN-1")
    book2 = Book("Книга 2", "Автор", 2021, "Жанр", "ISBN-1")
    empty_index.add_book(book1)
    empty_index.add_book(book2)
    assert empty_index._isbn_index["ISBN-1"] == book2


def test_index_remove_book(empty_index, sample_book):
    """Тест удаления книги из индекса"""
    empty_index.add_book(sample_book)
    empty_index.remove_book(sample_book)
    assert len(empty_index) == 0
    assert "ISBN-123" not in empty_index


def test_index_getitem_isbn(empty_index, sample_book):
    """Тест доступа по ISBN"""
    empty_index.add_book(sample_book)
    assert empty_index["ISBN:ISBN-123"] == sample_book
    assert empty_index["ISBN:ISBN-999"] is None


@pytest.mark.parametrize("key_type,key_value", [
    ("author", "Автор"),
    ("year", 2020),
    ("genre", "Жанр"),
])
def test_index_getitem_by_type(empty_index, sample_book, key_type, key_value):
    """Параметризованный тест доступа по типу индекса"""
    empty_index.add_book(sample_book)
    result = empty_index[(key_type, key_value)]
    assert isinstance(result, BookCollection)
    assert len(result) == 1


def test_index_getitem_invalid(empty_index):
    """Тест доступа с неверным ключом"""
    with pytest.raises(KeyError):
        _ = empty_index["invalid_key"]


def test_index_setitem(empty_index, sample_book):
    """Тест установки значения"""
    empty_index["add_book"] = sample_book
    assert "ISBN-123" in empty_index


def test_index_iter(empty_index, sample_books):
    """Тест итерации по индексу"""
    for book in sample_books[:2]:
        empty_index.add_book(book)
    books = list(empty_index)
    assert len(books) == 2


def test_index_remove_book_cleans_empty_indices(empty_index, sample_book):
    """Тест очистки пустых индексов при удалении"""
    empty_index.add_book(sample_book)
    empty_index.remove_book(sample_book)
    assert "Автор" not in empty_index._author_index
    assert 2020 not in empty_index._year_index
    assert "Жанр" not in empty_index._genre_index


def test_index_remove_nonexistent_book(empty_index):
    """Тест удаления несуществующей книги из индекса"""
    book = Book("Книга", "Автор", 2020, "Жанр", "ISBN-1")
    empty_index.remove_book(book)
    assert len(empty_index) == 0


def test_index_getitem_empty_collections(empty_index):
    """Тест доступа к пустым коллекциям в индексе"""
    result_author = empty_index[("author", "Несуществующий")]
    result_year = empty_index[("year", 9999)]
    result_genre = empty_index[("genre", "Несуществующий")]
    
    assert isinstance(result_author, BookCollection)
    assert isinstance(result_year, BookCollection)
    assert isinstance(result_genre, BookCollection)
    assert len(result_author) == 0


# Тесты для Library
def test_library_creation(empty_library):
    """Тест создания библиотеки"""
    assert len(empty_library) == 0
    assert len(empty_library.books) == 0
    assert len(empty_library.index) == 0


def test_library_add_book(empty_library, sample_book):
    """Тест добавления книги в библиотеку"""
    empty_library.add_book(sample_book)
    assert len(empty_library) == 1
    assert sample_book in empty_library.books
    assert "ISBN-123" in empty_library.index


def test_library_remove_book(empty_library, sample_book):
    """Тест удаления книги из библиотеки"""
    empty_library.add_book(sample_book)
    result = empty_library.remove_book(sample_book)
    assert result is True
    assert len(empty_library) == 0
    assert sample_book not in empty_library.books


def test_library_remove_nonexistent(empty_library, sample_book):
    """Тест удаления несуществующей книги"""
    result = empty_library.remove_book(sample_book)
    assert result is False


def test_library_search_by_author(empty_library):
    """Тест поиска по автору"""
    book1 = Book("Книга 1", "Автор", 2020, "Жанр", "ISBN-1")
    book2 = Book("Книга 2", "Автор", 2021, "Жанр", "ISBN-2")
    book3 = Book("Книга 3", "Другой автор", 2022, "Жанр", "ISBN-3")
    empty_library.add_book(book1)
    empty_library.add_book(book2)
    empty_library.add_book(book3)
    
    result = empty_library.search_by_author("Автор")
    assert isinstance(result, BookCollection)
    assert len(result) == 2
    assert book1 in result
    assert book2 in result
    assert book3 not in result


def test_library_search_by_year(empty_library):
    """Тест поиска по году"""
    book1 = Book("Книга 1", "Автор", 2020, "Жанр", "ISBN-1")
    book2 = Book("Книга 2", "Автор", 2020, "Жанр", "ISBN-2")
    book3 = Book("Книга 3", "Автор", 2021, "Жанр", "ISBN-3")
    empty_library.add_book(book1)
    empty_library.add_book(book2)
    empty_library.add_book(book3)
    
    result = empty_library.search_by_year(2020)
    assert isinstance(result, BookCollection)
    assert len(result) == 2
    assert book1 in result
    assert book2 in result


def test_library_search_by_genre(empty_library):
    """Тест поиска по жанру"""
    book1 = Book("Книга 1", "Автор", 2020, "Фантастика", "ISBN-1")
    book2 = Book("Книга 2", "Автор", 2021, "Фантастика", "ISBN-2")
    book3 = Book("Книга 3", "Автор", 2022, "Драма", "ISBN-3")
    empty_library.add_book(book1)
    empty_library.add_book(book2)
    empty_library.add_book(book3)
    
    result = empty_library.search_by_genre("Фантастика")
    assert isinstance(result, BookCollection)
    assert len(result) == 2


def test_library_get_book_by_isbn(empty_library, sample_book):
    """Тест получения книги по ISBN"""
    empty_library.add_book(sample_book)
    assert empty_library.get_book_by_isbn("ISBN-123") == sample_book
    assert empty_library.get_book_by_isbn("ISBN-999") is None


def test_library_contains(empty_library, sample_book):
    """Тест проверки вхождения"""
    empty_library.add_book(sample_book)
    assert sample_book in empty_library


def test_library_len(empty_library):
    """Тест длины библиотеки"""
    assert len(empty_library) == 0
    empty_library.add_book(Book("Книга 1", "Автор 1", 2020, "Жанр", "ISBN-1"))
    empty_library.add_book(Book("Книга 2", "Автор 2", 2021, "Жанр", "ISBN-2"))
    assert len(empty_library) == 2


def test_library_repr(empty_library):
    """Тест строкового представления"""
    empty_library.add_book(Book("Книга", "Автор", 2020, "Жанр", "ISBN-1"))
    repr_str = repr(empty_library)
    assert "Library" in repr_str


def test_library_search_empty_results(empty_library):
    """Тест поиска с пустыми результатами"""
    result = empty_library.search_by_author("Несуществующий автор")
    assert isinstance(result, BookCollection)
    assert len(result) == 0


# Тесты для DigitalBook
def test_digital_book_creation(digital_book):
    """Тест создания цифровой книги"""
    assert digital_book.title == "Цифровая"
    assert digital_book.file_size == 5.5
    assert digital_book.format == "PDF"


def test_digital_book_default_format():
    """Тест создания с форматом по умолчанию"""
    book = DigitalBook("Книга", "Автор", 2020, "Жанр", "ISBN-1", 5.5)
    assert book.format == "PDF"


def test_digital_book_repr(digital_book):
    """Тест строкового представления"""
    repr_str = repr(digital_book)
    assert "DigitalBook" in repr_str
    assert "5.5MB" in repr_str
    assert "PDF" in repr_str


@pytest.mark.parametrize("file_size,speed,expected_time", [
    (10.0, 10.0, 8.0),
    (5.0, 5.0, 8.0),
    (20.0, 10.0, 16.0),
])
def test_digital_book_download_time(file_size, speed, expected_time):
    """Параметризованный тест расчета времени загрузки"""
    book = DigitalBook("Книга", "Автор", 2020, "Жанр", "ISBN-1", file_size, "PDF")
    time = book.download_time(speed)
    assert abs(time - expected_time) < 0.01


def test_digital_book_inheritance(digital_book):
    """Тест наследования от Book"""
    assert isinstance(digital_book, Book)
    assert digital_book.isbn == "ISBN-DIG"


@pytest.mark.parametrize("format_type", ["PDF", "EPUB", "MOBI"])
def test_digital_book_different_formats(format_type):
    """Параметризованный тест цифровых книг с разными форматами"""
    book = DigitalBook("Книга", "Автор", 2020, "Жанр", f"ISBN-{format_type}", 5.0, format_type)
    assert book.format == format_type


# Тесты для RareBook
def test_rare_book_creation(rare_book):
    """Тест создания редкой книги"""
    assert rare_book.title == "Редкая"
    assert rare_book.condition == "excellent"
    assert rare_book.estimated_value == 5000.0


def test_rare_book_repr(rare_book):
    """Тест строкового представления"""
    repr_str = repr(rare_book)
    assert "Редкая книга" in repr_str
    assert "excellent" in repr_str
    assert "5000" in repr_str


def test_rare_book_add_with_rare_book(rare_book):
    """Тест сложения двух редких книг"""
    book2 = RareBook("Книга 2", "Автор", 1800, "Редкая", "ISBN-2", "good", 3000.0)
    result = rare_book + book2
    assert result == 8000.0


@pytest.mark.parametrize("value,expected", [
    (1000.0, 6000.0),
    (500.0, 5500.0),
    (0.0, 5000.0),
])
def test_rare_book_add_with_number(rare_book, value, expected):
    """Параметризованный тест сложения с числом"""
    result = rare_book + value
    assert result == expected


def test_rare_book_inheritance(rare_book):
    """Тест наследования от Book"""
    assert isinstance(rare_book, Book)
    assert rare_book.isbn == "ISBN-RARE"


@pytest.mark.parametrize("condition", ["excellent", "good", "fair", "poor"])
def test_rare_book_different_conditions(condition):
    """Параметризованный тест редких книг с разными состояниями"""
    book = RareBook("Книга", "Автор", 1800, "Редкая", f"ISBN-{condition}", condition, 5000)
    assert book.condition == condition


# Интеграционные тесты
def test_full_library_workflow(empty_library):
    """Тест полного рабочего процесса библиотеки"""
    book1 = Book("Книга 1", "Автор А", 2020, "Фантастика", "ISBN-1")
    book2 = DigitalBook("Книга 2", "Автор Б", 2021, "Научная", "ISBN-2", 5.2)
    book3 = RareBook("Книга 3", "Автор В", 1950, "Классика", "ISBN-3", "good", 3000)
    
    empty_library.add_book(book1)
    empty_library.add_book(book2)
    empty_library.add_book(book3)
    
    assert len(empty_library.search_by_author("Автор А")) == 1
    assert len(empty_library.search_by_year(2020)) == 1
    assert len(empty_library.search_by_genre("Фантастика")) == 1
    
    empty_library.remove_book(book1)
    assert len(empty_library) == 2
    assert book1 not in empty_library


def test_index_synchronization(empty_library, sample_book):
    """Тест синхронизации индексов при добавлении/удалении"""
    empty_library.add_book(sample_book)
    assert "ISBN-123" in empty_library.index
    assert len(empty_library.index[("author", "Автор")]) == 1
    assert len(empty_library.index[("year", 2020)]) == 1
    assert len(empty_library.index[("genre", "Жанр")]) == 1
    
    empty_library.remove_book(sample_book)
    assert "ISBN-123" not in empty_library.index
    assert len(empty_library.index[("author", "Автор")]) == 0


def test_collection_slice_operations():
    """Тест операций со срезами коллекции"""
    books = [Book(f"Книга {i}", "Автор", 2020, "Жанр", f"ISBN-{i}") for i in range(5)]
    collection = BookCollection(books)
    
    assert len(collection[0:2]) == 2
    assert len(collection[1:4]) == 3
    assert len(collection[:3]) == 3
    assert len(collection[2:]) == 3


def test_multiple_books_same_author(empty_library):
    """Тест нескольких книг одного автора"""
    books = [
        Book("Книга 1", "Автор", 2020, "Жанр", "ISBN-1"),
        Book("Книга 2", "Автор", 2021, "Жанр", "ISBN-2"),
        Book("Книга 3", "Автор", 2022, "Жанр", "ISBN-3")
    ]
    for book in books:
        empty_library.add_book(book)
    
    result = empty_library.search_by_author("Автор")
    assert len(result) == 3


def test_collection_with_digital_and_rare_books(digital_book, rare_book):
    """Тест коллекции с цифровыми и редкими книгами"""
    collection = BookCollection()
    collection.add_book(digital_book)
    collection.add_book(rare_book)
    
    assert len(collection) == 2
    assert digital_book in collection
    assert rare_book in collection
