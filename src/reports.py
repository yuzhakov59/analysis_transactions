import json
import requests

def load_financial_data(settings_file="user_settings.json"):
    """
    Загружает настройки пользователя из JSON-файла, получает актуальные
    данные по валютам и акциям, и отображает их.
    """
    try:
        with open(settings_file, 'r', encoding='utf-8') as f:
            user_settings = json.load(f)
    except FileNotFoundError:
        print(f"Ошибка: Файл настроек '{settings_file}' не найден.")
        return
    except json.JSONDecodeError:
        print(f"Ошибка: Файл настроек '{settings_file}' имеет некорректный JSON-формат.")
        return

    # Получение настроек для валют и акций
    currencies_to_display = user_settings.get("user_currencies", [])
    stocks_to_display = user_settings.get("user_stocks", [])

    # Обработка валют
    if currencies_to_display:
        print("\nКурсы валют:")
        for currency_code in currencies_to_display:
            try:
                response = requests.get(f"YOUR_CURRENCY_API_ENDPOINT/{currency_code}")
                data = response.json()
                rate = data.get("rate") # Или другой ключ, зависящий от API
                print(f"{currency_code}: {rate}")
            except Exception as e:
                print(f"Не удалось получить данные по {currency_code}: {e}")
            print(f"{currency_code}: (Данные API)") # Заглушка

    # Обработка акций
    if stocks_to_display:
        print("\nКотировки акций:")
        for stock_symbol in stocks_to_display:

            try:
                response = requests.get(f"YOUR_STOCK_API_ENDPOINT/{stock_symbol}")
                data = response.json()
                price = data.get("price") # Или другой ключ, зависящий от API
                print(f"{stock_symbol}: {price}")
            except Exception as e:
                print(f"Не удалось получить данные по {stock_symbol}: {e}")
            print(f"{stock_symbol}: (Данные API)")
