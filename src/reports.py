import os
import json
import requests
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv('API_KEY')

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
                url = f"https://api.apilayer.com/exchangerates_data/latest?base={currency_code}"
                # Добавляем API ключ в заголовок запроса, как требует документация API.
                headers = {
                    "apikey": API_KEY
                }

                response = requests.get(url, headers=headers)
                response.raise_for_status()  # Проверка на ошибки HTTP (4xx, 5xx)
                data = response.json()
                rate = data.get("rates")
                rat = rate.get("RUB")
                print(f"{currency_code} = {rat}руб.")
            except requests.exceptions.RequestException as e:
                print(f"Ошибка сети при получении данных по {currency_code}: {e}")
            except json.JSONDecodeError:
                print(f"Ошибка декодирования JSON при получении данных по {currency_code}.")
            except Exception as e:
                print(f"Непредвиденная ошибка при получении данных по {currency_code}: {e}")

    # Обработка акций
    if stocks_to_display:
        print("\nКотировки акций:")
        for stock_symbol in stocks_to_display:
            try:
                url = f"https://api.apilayer.com/exchangerates_data/latest?base={stock_symbol}"
                # Добавляем API ключ в заголовок запроса, как требует документация API.
                headers = {
                    "apikey": API_KEY
                }

                response = requests.get(url, headers=headers)
                response.raise_for_status()  # Проверка на ошибки HTTP (4xx, 5xx)
                data = response.json()
                rate = data.get("rates")
                rat = rate.get("RUB")
                print(f"{currency_code} = {rat}руб.")
            except requests.exceptions.RequestException as e:
                print(f"Ошибка сети при получении данных по {stock_symbol}: {e}")
            except json.JSONDecodeError:
                print(f"Ошибка декодирования JSON при получении данных по {stock_symbol}.")
            except Exception as e:
                print(f"Непредвиденная ошибка при получении данных по {stock_symbol}: {e}")
