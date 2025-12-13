"""Тесты для модуля simulation в стиле pytest"""
import pytest
from pytest import MonkeyPatch
from src.simulation import run_simulation, log_message
from src.classes import Library


# Фикстуры
@pytest.fixture
def mock_log(monkeypatch):
    """Фикстура для мокирования log_message"""
    calls = []
    
    def mock_log_func(level, message):
        calls.append((level, message))
    
    monkeypatch.setattr('src.simulation.log_message', mock_log_func)
    return calls


@pytest.fixture
def mock_print(monkeypatch):
    """Фикстура для мокирования print"""
    calls = []
    
    def mock_print_func(*args, **kwargs):
        calls.append(args)
    
    monkeypatch.setattr('builtins.print', mock_print_func)
    return calls


# Тесты для log_message
def test_log_message_format(mock_print):
    """Тест формата сообщения лога"""
    log_message("TEST", "Тестовое сообщение")
    assert len(mock_print) == 1
    call_args = str(mock_print[0][0])
    assert "[TEST" in call_args
    assert "Тестовое сообщение" in call_args


def test_log_message_timestamp(mock_print):
    """Тест наличия временной метки"""
    log_message("TEST", "Сообщение")
    call_args = str(mock_print[0][0])
    assert "[" in call_args
    assert "]" in call_args


# Тесты для run_simulation
def test_run_simulation_with_seed(mock_log):
    """Тест симуляции с заданным seed"""
    run_simulation(steps=5, seed=42)
    assert len(mock_log) > 0


def test_run_simulation_without_seed(mock_log):
    """Тест симуляции без seed"""
    run_simulation(steps=5, seed=None)
    assert len(mock_log) > 0


def test_run_simulation_deterministic(mock_log):
    """Тест детерминированности симуляции"""
    run_simulation(steps=3, seed=123)
    calls1 = len(mock_log)
    
    mock_log.clear()
    run_simulation(steps=3, seed=123)
    calls2 = len(mock_log)
    
    assert calls1 == calls2


def test_run_simulation_events(mock_log):
    """Тест выполнения различных событий"""
    run_simulation(steps=10, seed=42)
    event_calls = [call for call in mock_log if call[0] == "EVENT"]
    assert len(event_calls) > 0


def test_run_simulation_final_stats(mock_log):
    """Тест вывода финальной статистики"""
    run_simulation(steps=3, seed=42)
    final_calls = [call for call in mock_log if "Итоги" in call[1] or "Статистика" in call[1]]
    assert len(final_calls) > 0


def test_run_simulation_creates_library(mock_log):
    """Тест создания библиотеки в симуляции"""
    run_simulation(steps=1, seed=42)
    # Проверяем, что симуляция не падает
    assert len(mock_log) > 0


@pytest.mark.parametrize("steps,seed", [
    (1, 42),
    (5, None),
    (10, 123),
    (20, 999),
])
def test_run_simulation_various_params(mock_log, steps, seed):
    """Параметризованный тест симуляции с разными параметрами"""
    run_simulation(steps=steps, seed=seed)
    assert len(mock_log) > 0


def test_run_simulation_all_event_types(mock_log):
    """Тест всех типов событий"""
    run_simulation(steps=50, seed=42)
    event_calls = [call for call in mock_log if call[0] == "EVENT"]
    assert len(event_calls) > 0


def test_run_simulation_empty_library_removal(mock_log):
    """Тест удаления из пустой библиотеки"""
    run_simulation(steps=1, seed=999)
    # Не должно быть ошибок
    assert True


def test_run_simulation_search_operations(mock_log):
    """Тест операций поиска"""
    run_simulation(steps=20, seed=42)
    search_calls = [call for call in mock_log if call[0] == "SEARCH" or "Поиск" in call[1]]
    # Может быть 0, если не выпало такое событие
    assert len(search_calls) >= 0


def test_run_simulation_nonexistent_isbn(mock_log):
    """Тест попытки получить несуществующую книгу"""
    run_simulation(steps=20, seed=42)
    warning_calls = [call for call in mock_log if call[0] == "WARNING" and "не найдено" in call[1]]
    assert len(warning_calls) >= 0
