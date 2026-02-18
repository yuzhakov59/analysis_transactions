import pandas as pd


from src.utils import excel_to_python, find_dictionaries_in_date_range, top_5


def test_excel_to_python_success(dummy_excel_file):
    """
    Тестирует успешное чтение XLSX файла.
    """
    # Вызываем функцию с путем к созданному фиктивному файлу
    df_result = excel_to_python(dummy_excel_file)

    # Проверяем, что DataFrame не пустой
    assert df_result is not None
    assert not df_result.empty
    # Проверяем, что данные считаны корректно
    assert df_result.iloc[0]['Сумма'] == 100.50
    assert df_result.iloc[1]['Категория'] == 'Транспорт'


def test_find_dictionaries_in_date_range_no_results():
    """Тест, когда нет записей в заданном диапазоне."""
    data = {
        'ID': [1, 2],
        'Дата операции': ['2023-01-15 10:00:00', '2023-01-25 16:00:00'],
        'Сумма': [100, 250]
    }
    df = pd.DataFrame(data)
    start = '2023-01-18 00:00:00'
    end = '2023-01-22 23:59:59'
    expected_output = []
    assert find_dictionaries_in_date_range(df.copy(), start, end) == expected_output


def test_find_dictionaries_in_date_range_empty_dataframe():
    """Тест с пустым DataFrame."""
    df = pd.DataFrame(columns=['ID', 'Дата операции', 'Сумма'])
    start = '2023-01-18 00:00:00'
    end = '2023-01-22 23:59:59'
    expected_output = []
    assert find_dictionaries_in_date_range(df.copy(), start, end) == expected_output


def test_find_dictionaries_in_date_range_invalid_date_format_start():
    """Тест с некорректным форматом начальной даты."""
    data = {
        'ID': [1],
        'Дата операции': ['2023-01-15 10:00:00'],
        'Сумма': [100]
    }
    df = pd.DataFrame(data)
    start = '18-01-2023'
    end = '2023-01-22 23:59:59'
    assert find_dictionaries_in_date_range(df.copy(), start, end) == []


def test_find_dictionaries_in_date_range_invalid_date_format_end():
    """Тест с некорректным форматом конечной даты."""
    data = {
        'ID': [1],
        'Дата операции': ['2023-01-15 10:00:00'],
        'Сумма': [100]
    }
    df = pd.DataFrame(data)
    start = '2023-01-18 00:00:00'
    end = '22/01/2023'
    assert find_dictionaries_in_date_range(df.copy(), start, end) == []


def test_find_dictionaries_in_date_range_missing_date_column():
    """Тест, когда отсутствует столбец 'Дата операции'."""
    data = {
        'ID': [1],
        'Время операции': ['2023-01-15 10:00:00'],
        'Сумма': [100]
    }
    df = pd.DataFrame(data)
    start = '2023-01-18 00:00:00'
    end = '2023-01-22 23:59:59'
    assert find_dictionaries_in_date_range(df.copy(), start, end) == []


def test_find_dictionaries_in_date_range_invalid_date_format():
    """
    Тестирует обработку некорректного формата входных дат.
    Функция должна вернуть пустой список и вывести сообщение об ошибке.
    """
    data = {
        'ID': [1],
        'Дата операции': ['2023-01-15 10:00:00'],
        'Сумма': [100]
    }
    df = pd.DataFrame(data)
    start = '18-01-2023 10:00:00'
    end = '2023-01-22 23:59:59'

    result = find_dictionaries_in_date_range(df.copy(), start, end)
    assert result == [], "Тест invalid date format не пройден: ожидался пустой список"


def test_find_dictionaries_in_date_range_missing_column():
    """
    Тестирует случай, когда отсутствует необходимый столбец 'Дата операции'.
    Функция должна вернуть пустой список и вывести сообщение об ошибке.
    """
    data = {
        'ID': [1],
        'Время операции': ['2023-01-15 10:00:00'],
        'Сумма': [100]
    }
    df = pd.DataFrame(data)
    start = '2023-01-18 00:00:00'
    end = '2023-01-22 23:59:59'

    result = find_dictionaries_in_date_range(df.copy(), start, end)
    assert result == [], "Тест missing column не пройден: ожидался пустой список"


def test_top_5_basic():
    """Тест для базового случая с достаточным количеством транзакций."""
    data = [
        {'Номер карты': '1234', 'Дата операции': '2023-01-15 10:00:00', 'Сумма операции': 100.50},
        {'Номер карты': '5678', 'Дата операции': '2023-01-18 14:30:00', 'Сумма операции': 200.00},
        {'Номер карты': '1234', 'Дата операции': '2023-01-20 09:00:00', 'Сумма операции': 150.25},
        {'Номер карты': '9012', 'Дата операции': '2023-01-22 11:00:00', 'Сумма операции': 300.75},
        {'Номер карты': '5678', 'Дата операции': '2023-01-25 16:00:00', 'Сумма операции': 50.00},
        {'Номер карты': '1234', 'Дата операции': '2023-01-28 10:00:00', 'Сумма операции': 250.50},
    ]

    # Ожидаемый результат (самые маленькие суммы, т.к. функция сортирует по возрастанию)
    expected_output = {
        '2023-01-25 16:00:00': 50.00,
        '2023-01-15 10:00:00': 100.50,
        '2023-01-20 09:00:00': 150.25,
        '2023-01-18 14:30:00': 200.00,
        '2023-01-28 10:00:00': 250.50,
    }

    result = top_5(data)
    assert result == expected_output, "Тест basic case не пройден"


def test_top_5_less_than_5_transactions():
    """Тест, когда транзакций меньше 5."""
    data = [
        {'Номер карты': '1234', 'Дата операции': '2023-01-15 10:00:00', 'Сумма операции': 100.50},
        {'Номер карты': '5678', 'Дата операции': '2023-01-18 14:30:00', 'Сумма операции': 200.00},
    ]
    expected_output = {
        '2023-01-15 10:00:00': 100.50,
        '2023-01-18 14:30:00': 200.00,
    }
    result = top_5(data)
    assert result == expected_output, "Тест less than 5 transactions не пройден"


def test_top_5_empty_list():
    """Тест с пустым списком входных данных."""
    data = []
    expected_output = {}
    result = top_5(data)
    assert result == expected_output, "Тест empty list не пройден"
