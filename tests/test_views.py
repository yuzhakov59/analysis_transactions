import json

from unittest.mock import patch
from src.views import load_financial_data


def test_load_financial_data_success(mock_json_file):
    """
    Тестирует успешную загрузку данных из корректного JSON-файла.
    """
    # Настройки, которые должны быть в файле
    mock_data = {"api_key": "test_key", "symbols": ["USD", "EUR"]}

    # Имитируем содержимое файла
    mock_json_file.return_value.__enter__.return_value.read.return_value = json.dumps(mock_data)

    # Используем patch для подмены функции open
    with patch("builtins.open", mock_json_file) as mocked_file:
        settings = load_financial_data("test_settings.json")

        # Проверяем, что функция open была вызвана с правильными аргументами
        mocked_file.assert_called_once_with("test_settings.json", 'r', encoding='utf-8')

        # Проверяем, что возвращенные настройки соответствуют ожидаемым
        assert settings == mock_data
        # Проверяем, что данные были декодированы из JSON
        assert json.loads(mock_json_file.return_value.__enter__.return_value.read.return_value) == mock_data


def test_load_financial_data_file_not_found():
    """
    Тестирует случай, когда файл настроек не найден.
    Ожидается возврат None и вывод сообщения об ошибке.
    """
    # Имитируем исключение FileNotFoundError при попытке открыть файл
    with patch("builtins.open", side_effect=FileNotFoundError("File not found")):
        settings = load_financial_data("non_existent_settings.json")
        # Проверяем, что возврат был None
        assert settings is None


def test_load_financial_data_invalid_json(mock_json_file):
    """
    Тестирует случай, когда файл настроек содержит некорректный JSON.
    Ожидается возврат None и вывод сообщения об ошибке.
    """
    # Имитируем содержимое файла с некорректным JSON
    mock_json_file.return_value.__enter__.return_value.read.return_value = "{'invalid_json': 'missing_quotes'"

    with patch("builtins.open", mock_json_file) as mocked_file:
        settings = load_financial_data("invalid_settings.json")

        # Проверяем, что возврат был None
        assert settings is None
        # Проверяем, что open был вызван
        mocked_file.assert_called_once_with("invalid_settings.json", 'r', encoding='utf-8')


def test_load_financial_data_empty_file(mock_json_file):
    """
    Тестирует случай, когда файл настроек пустой.
    json.load() вернет ошибку, если файл пуст.
    """
    # Имитируем пустой файл
    mock_json_file.return_value.__enter__.return_value.read.return_value = ""

    with patch("builtins.open", mock_json_file) as mocked_file:
        settings = load_financial_data("empty_settings.json")

        # Проверяем, что возврат был None (ошибка json.JSONDecodeError)
        assert settings is None
        mocked_file.assert_called_once_with("empty_settings.json", 'r', encoding='utf-8')
