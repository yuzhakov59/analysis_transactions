import re


def process_bank_search(data_filtr: list[dict], request_from_user: str) -> list[dict]:
    """
    Итерация по списку словарей для поиска банковских транзакций.
    Возвращает транзакции, где запрос найден в описании или категории.
    """
    results = []
    search_term = request_from_user.lower()

    for transaction in data_filtr:
        # Извлекаем значения полей, обрабатываем None/пустые значения
        category = str(transaction.get('Категория', '')).lower()
        description = str(transaction.get('Описание', '')).lower()

        # Объединяем поля для поиска
        text_to_search = f"{category} {description}".strip()

        # Поиск точного слова с помощью regex (границы слов \b)
        # re.escape() экранирует спецсимволы в запросе
        pattern = r'\b' + re.escape(search_term) + r'\b'

        if re.search(pattern, text_to_search):  # Если найдено совпадение
            results.append(transaction.copy())  # Добавляем копию словаря

    return results  # Возвращаем отфильтрованный список
