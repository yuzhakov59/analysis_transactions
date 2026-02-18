from src.services import process_bank_search


def test_process_bank_search_found_in_description(sample_data):
    """Тестирует поиск по описанию."""
    request = "продукты"
    expected = [{"Категория": "Покупки", "Описание": "Магазин Продукты", "Сумма": "1000.00"}]
    assert process_bank_search(sample_data, request) == expected


def test_process_bank_search_found_in_category(sample_data):
    """Тестирует поиск по категории."""
    request = "еда"
    expected = [
        {"Категория": "Еда", "Описание": "Ресторан", "Сумма": "2000.00"}
    ]
    assert process_bank_search(sample_data, request) == expected


def test_process_bank_search_case_insensitive(sample_data):
    """Тестирует регистронезависимый поиск."""
    request = "ПЕРЕВОД"
    expected = [
        {"Категория": "Переводы", "Описание": "Перевод другу", "Сумма": "5000.00"}
    ]
    assert process_bank_search(sample_data, request) == expected


def test_process_bank_search_no_results(sample_data):
    """Тестирует случай, когда запрос не найден."""
    request = "автомобиль"
    expected = []
    assert process_bank_search(sample_data, request) == expected


def test_process_bank_search_empty_data():
    """Тестирует поиск по пустому списку данных."""
    request = "что угодно"
    expected = []
    assert process_bank_search([], request) == expected


def test_process_bank_search_with_none_values(sample_data):
    """Тестирует обработку None значений в словарях."""
    request = "услуг"
    expected = [
        {"Категория": None, "Описание": "Оплата услуг", "Сумма": "500.00"}
    ]
    assert process_bank_search(sample_data, request) == expected


def test_process_bank_search_word_boundary(sample_data):
    """Тестирует, что поиск ищет полные слова."""
    request = "оде"
    expected = []
    assert process_bank_search(sample_data, request) == expected
