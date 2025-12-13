from src.classes import Book, Library, DigitalBook, RareBook
from src.simulation import run_simulation



def main():
    """Основная функция программы"""
    print("=" * 50)
    print("СИМУЛЯЦИЯ БИБЛИОТЕКИ")
    print("=" * 50)
    
    # Демонстрация детерминированной симуляции
    print("\n1. Детерминированная симуляция (seed=42):")
    run_simulation(steps=10, seed=42)
    
    print("\n" + "=" * 50)
    
    # Демонстрация случайной симуляции
    print("\n2. Случайная симуляция:")
    run_simulation(steps=15)
    
    print("\n" + "=" * 50)
    
    # Демонстрация работы коллекций
    print("\n3. Демонстрация пользовательских коллекций:")
    
    # Создаем библиотеку
    lib = Library()
    
    # Добавляем несколько книг
    book1 = Book("Книга 1", "Автор А", 2020, "Фантастика", "ISBN-001")
    book2 = DigitalBook("Книга 2", "Автор Б", 2021, "Научная", "ISBN-002", 5.2)
    book3 = RareBook("Книга 3", "Автор В", 1950, "Классика", "ISBN-003", "good", 3000)
    
    lib.add_book(book1)
    lib.add_book(book2)
    lib.add_book(book3)
    
    # Демонстрация BookCollection
    print(f"BookCollection длина: {len(lib.books)}")
    print(f"Доступ по индексу: {lib.books[0]}")
    print(f"Срез: {list(lib.books[0:2])}")
    print(f"Итерация:")
    for book in lib.books:
        print(f"  - {book}")
    
    # Демонстрация LibraryIndex
    print(f"\nLibraryIndex:")
    print(f"Поиск по автору 'Автор А': {lib.index[('author', 'Автор А')]}")
    print(f"Поиск по ISBN: {lib.index['ISBN:ISBN-002']}")
    print(f"Содержит ISBN-001: {'ISBN-001' in lib.index}")
    
    # Демонстрация магических методов
    print(f"\nМагические методы:")
    print(f"Библиотека содержит book1: {book1 in lib}")
    print(f"Стоимость двух редких книг: {book3 + 1000}")

if __name__ == "__main__":
    main()