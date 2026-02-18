import pytest
import pandas as pd
import datetime
from unittest.mock import mock_open, patch


@pytest.fixture
def sample_data():
    return [
        {"Категория": "Покупки", "Описание": "Магазин Продукты", "Сумма": "1000.00"},
        {"Категория": "Переводы", "Описание": "Перевод другу", "Сумма": "5000.00"},
        {"Категория": "Развлечения", "Описание": "Кинотеатр", "Сумма": "1500.00"},
        {"Категория": "Покупки", "Описание": "Одежда", "Сумма": "3000.00"},
        {"Категория": "Еда", "Описание": "Ресторан", "Сумма": "2000.00"},
        {"Категория": None, "Описание": "Оплата услуг", "Сумма": "500.00"},
        {"Категория": "Покупки", "Описание": "", "Сумма": "700.00"}
    ]


@pytest.fixture(scope="module")
def dummy_excel_file(tmp_path_factory):
    """
    Создает фиктивный XLSX файл для использования в тестах.
    """
    file_dir = tmp_path_factory.mktemp("data")
    file_path = file_dir / "test_operations.xlsx"

    # Создаем DataFrame с данными, включая колонку 'Дата операции'
    data = {
        'Дата операции': [
            datetime.datetime(2023, 10, 26, 10, 30, 0),
            datetime.datetime(2023, 10, 26, 11, 0, 0)
        ],
        'Сумма': [100.50, 200.00],
        'Категория': ['Еда', 'Транспорт']
    }
    df = pd.DataFrame(data)

    # Записываем DataFrame в XLSX файл
    # sheet_name должен совпадать с ожидаемым в функции
    with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Отчет по операциям', index=False)

    return str(file_path)


@pytest.fixture
def mock_json_file():
    """Фикстура для создания моков JSON-файлов."""
    return mock_open()
