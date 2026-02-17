import re
from datetime import datetime, timedelta
import datetime


def report_decorator(filename=None):
    """
    Декоратор для функций-отчетов, который записывает результат в файл.
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)

            # Определяем имя файла
            if filename is None:
                default_filename = f"{func.__name__}.txt"
                save_path = default_filename
            else:
                save_path = filename + ".txt" # Добавляем расширение .txt

            # Записываем результат в файл
            try:
                with open(save_path, "w", encoding="utf-8") as f:
                    f.write(str(result))
                print(f"Отчет успешно сохранен в файл: {save_path}")
            except IOError as e:
                print(f"Ошибка при записи в файл {save_path}: {e}")

            return result
        return wrapper
    return decorator


@report_decorator()
def expenses_category(data_frame, category_name, entering_date_str=None):
    """
    Фильтрует транзакции по категории в пределах 90 дней до указанной даты.
    """
    try:
        # Определение конечной даты
        if entering_date_str:
            end_dt = datetime.strptime(entering_date_str, '%Y-%m-%d %H:%M:%S')
        else:
            # Если дата не указана, берем текущую
            end_dt = datetime.now()
        # Вычисление начальной даты (90 дней назад)
        start_dt = end_dt - timedelta(days=90)
        print(start_dt)
        print(end_dt)

        filtered_df = data_frame[
            (data_frame['Дата операции'] >= start_dt) &
            (data_frame['Дата операции'] <= end_dt)
        ]

        # Преобразование отфильтрованного DataFrame в список словарей
        result_list = filtered_df.to_dict(orient='records')
        print(result_list)

    except KeyError as e:
        print(f"Ошибка: В DataFrame отсутствует ожидаемый столбец '{e}'.")
        return []
    except ValueError:
        print("Ошибка: Некорректный формат даты для entering_date_str. Пожалуйста, используйте 'YYYY-MM-DD HH:MM:SS'.")
        return []
    except Exception as e:
        print(f"Произошла непредвиденная ошибка при фильтрации по дате: {e}")
        return []

    results = []

    search_term = category_name.lower()

    for transaction in result_list:
        print(transaction)
        # Получение значения категории, безопасная обработка отсутствующих ключей
        category = str(transaction.get('Категория', '')).lower()

        pattern = r'\b' + re.escape(search_term) + r'\b'

        if re.search(pattern, category):
            # Добавление копии транзакции, чтобы избежать изменений в исходном DataFrame
            results.append(transaction.copy())

    print(results)

    return results
