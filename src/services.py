import re
from src.utils import data_frame


def process_bank_search(data_frame:list[dict], search:str)->list[dict]:
    """
    Функция для поиска банковских операций по строке в описании.
    """

    results = []
    for transaction in data_frame:
    # Получаем описание транзакции, приводим к нижнему регистру
        description = transaction.get('description').lower()
        search = search.lower()
        if re.search(r'\b' + re.escape(search) + r'\b', description):
            results.append(transaction)

    return results