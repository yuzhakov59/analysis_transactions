import os
import json
import requests

from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv('API_KEY')
API_KEY_1 = os.getenv('API_KEY_1')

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
    return user_settings

    # Получение настроек для валют и акций
currencies_to_display = load_financial_data().get("user_currencies", [])
stocks_to_display = load_financial_data().get("user_stocks", [])

def currencies_display():
    print("\nКурсы валют:")
    result = []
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
            result.append({"currency": currency_code, "rate": round(rat, 2)})
            print(f"{currency_code} = {rat}руб.")
        except requests.exceptions.RequestException as e:
            print(f"Ошибка сети при получении данных по {currency_code}: {e}")
        except json.JSONDecodeError:
            print(f"Ошибка декодирования JSON при получении данных по {currency_code}.")
        except Exception as e:
            print(f"Непредвиденная ошибка при получении данных по {currency_code}: {e}")

    return result

def stocks_display():
    print("\nКотировки акций:")
    result = []
    for stock_symbol in stocks_to_display:
        try:
            url = f"https://financialmodelingprep.com/stable/profile?symbol={stock_symbol}&apikey={API_KEY_1}"

            response = requests.get(url)
            response.raise_for_status()  # Проверка на ошибки HTTP (4xx, 5xx)
            data = response.json()
            price = data[0]['price']
            result.append({"stock": stock_symbol, "price": price})
            print(f"{stock_symbol} = {price}USD.")
        except requests.exceptions.RequestException as e:
            print(f"Ошибка сети при получении данных по {stock_symbol}: {e}")
        except json.JSONDecodeError:
            print(f"Ошибка декодирования JSON при получении данных по {stock_symbol}.")
        except Exception as e:
            print(f"Непредвиденная ошибка при получении данных по {stock_symbol}: {e}")

    return result
