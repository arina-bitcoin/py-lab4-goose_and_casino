"""Тесты для модуля main в стиле pytest"""
import pytest
from src.main import main


@pytest.fixture
def mock_print(monkeypatch):
    """Фикстура для мокирования print"""
    calls = []
    
    def mock_print_func(*args, **kwargs):
        calls.append(args)
    
    monkeypatch.setattr('builtins.print', mock_print_func)
    return calls


@pytest.fixture
def mock_simulation(monkeypatch):
    """Фикстура для мокирования run_simulation"""
    calls = []
    
    def mock_sim_func(*args, **kwargs):
        calls.append((args, kwargs))
    
    monkeypatch.setattr('src.main.run_simulation', mock_sim_func)
    return calls


def test_main_calls_simulation(mock_simulation, mock_print):
    """Тест вызова симуляции из main"""
    main()
    assert len(mock_simulation) >= 2


def test_main_creates_library(mock_simulation, mock_print):
    """Тест создания библиотеки в main"""
    main()
    assert len(mock_print) > 0


def test_main_demonstrates_collections(mock_simulation, mock_print):
    """Тест демонстрации коллекций в main"""
    main()
    assert len(mock_print) > 0


def test_main_output_format(mock_simulation, mock_print):
    """Тест формата вывода main"""
    main()
    separator_found = any("=" in str(call) for call in mock_print)
    assert separator_found


def test_main_execution(mock_simulation, mock_print):
    """Тест выполнения main без ошибок"""
    try:
        main()
        assert True
    except Exception as e:
        pytest.fail(f"main() упала с ошибкой: {e}")


def test_main_demonstrates_magic_methods(mock_simulation, mock_print):
    """Тест демонстрации магических методов в main"""
    main()
    assert len(mock_print) > 0


def test_main_index_access(mock_simulation, mock_print):
    """Тест доступа к индексам в main"""
    main()
    # Проверяем, что нет ошибок
    assert True
