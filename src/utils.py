import pandas as pd
import datetime


def get_time_day():
  """
  Определяет время суток (ночь, вечер, день, утро) на основе текущего времени.
  """
  now = datetime.datetime.now()
  hour = now.hour

  if 5 <= hour < 12:
    return "Доброе утро!"
  elif 12 <= hour < 17:
    return "Добрый день!"
  elif 17 <= hour < 22:
    return "Добрый вечер!"
  else:
    return "Доброй ночи!"


def excel_to_python(file_path):
    """
    Преобразует данные из Excel файла XLSX
    """
    try:
        # Читаем XLSX файл в DataFrame pandas
        df = pd.read_excel(file_path, sheet_name='Отчет по операциям', parse_dates=['Дата операции'],
                               date_format='%d.%m.%Y %H:%M:%S')
        print("XLSX файл успешно прочитан.")
        return df
    except FileNotFoundError:
        print(f"Ошибка: Файл '{file_path}' не найден.")
        return None
    except Exception as e:
        print(f"Произошла ошибка при чтении файла: {e}")
        return None


def find_dictionaries_in_date_range(data_frame: pd.DataFrame, start_date: str, end_date: str) -> list:
    """
    Фильтрует DataFrame по диапазону дат и возвращает результат в виде списка словарей.
    """
    try:
        # Преобразуем строковые даты в объекты datetime
        start_dt = datetime.datetime.strptime(start_date, '%Y-%m-%d %H:%M:%S')
        end_dt = datetime.datetime.strptime(end_date, '%Y-%m-%d %H:%M:%S')

        # Для фильтрации только по дате, можно использовать .dt.date
        filtered_df = data_frame[
            (data_frame['Дата операции'] >= start_dt) &
            (data_frame['Дата операции'] <= end_dt)
        ]

        # Преобразуем отфильтрованный DataFrame в список словарей
        result_list = filtered_df.to_dict(orient='records')

    except KeyError:
        print("Ошибка: В DataFrame отсутствует столбец 'Дата операции'.")
        return []
    except ValueError:
        print("Ошибка: Некорректный формат дат. Пожалуйста, используйте 'YYYY-MM-DD HH:MM:SS'.")
        return []
    except Exception as e:
        print(f"Произошла непредвиденная ошибка: {e}")
        return []

    return result_list


def info_card(data_filtr):
    """
    Обрабатывает список словарей с информацией об операциях по картам,
    выводит номер каждой уникальной карты и суммарную сумму операций по ней.
    """
    sums_by_card = {}

    # Итерируемся по каждому элементу (операции) в исходном списке.
    for item in data_filtr:
        card_number = item.get('Номер карты')  # Получаем номер карты, безопасно.
        operation_sum = item.get('Сумма операции', 0) # Получаем сумму операции, 0 если отсутствует.

        # Проверяем, есть ли уже этот номер карты в нашем словаре.
        if card_number in sums_by_card:
            # Если есть, добавляем текущую сумму к уже накопленной.
            sums_by_card[card_number] += round(operation_sum, 2)
        else:
            # Если карты еще нет, добавляем ее в словарь с текущей суммой.
            sums_by_card[card_number] = round(operation_sum, 2)

    for card, total_sum in sums_by_card.items():
        cashback = abs(total_sum/100)
        print(f"Номер карты: {card}, Общая сумма операций: {total_sum}, Кешбэк: {round(cashback, 2)}")

    return sums_by_card


def top_5(data_filtr):
    """
        Обрабатывает список словарей с информацией об операциях по картам,
        выводит Топ-5 транзакций по сумме платежа.
        """
    sums_by_card = {}

    # Итерируемся по каждому элементу (операции) в исходном списке.
    for item in data_filtr:
        data_oper = item.get('Дата операции')  # Получаем номер карты, безопасно.
        operation_sum = item.get('Сумма операции', 0)  # Получаем сумму операции, 0 если отсутствует.

        # добавляем в словарь с текущей суммой.
        sums_by_card[data_oper] = operation_sum

    sorted_items = sorted(sums_by_card.items(), key=lambda x: x[1], reverse=False)
    sorted_items_5 = {}

    print("Топ-5 транзакций по сумме:")
    for i in range(min(5, len(sorted_items))):
        sorted_items_5.update({sorted_items[i][0]: sorted_items[i][1]})
        print(f"Дата: {sorted_items[i][0]}, Сумма: {sorted_items[i][1]}")

    return sorted_items_5
