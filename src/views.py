import os
import json
import requests

from dotenv import load_dotenv
from src.utils import get_time_day


time_day =get_time_day()
# JSON-ответ
data = {
  "greeting": time_day,
  "cards": [
    {
      "last_digits": "5814",
      "total_spent": 1262.00,
      "cashback": 12.62
    },
    {
      "last_digits": "7512",
      "total_spent": 7.94,
      "cashback": 0.08
    }
  ],
  "top_transactions": [
    {
      "date": "21.12.2021",
      "amount": 1198.23,
      "category": "Переводы",
      "description": "Перевод Кредитная карта. ТП 10.2 RUR"
    },
    {
      "date": "20.12.2021",
      "amount": 829.00,
      "category": "Супермаркеты",
      "description": "Лента"
    },
    {
      "date": "20.12.2021",
      "amount": 421.00,
      "category": "Различные товары",
      "description": "Ozon.ru"
    },
    {
      "date": "16.12.2021",
      "amount": -14216.42,
      "category": "ЖКХ",
      "description": "ЖКУ Квартира"
    },
    {
      "date": "16.12.2021",
      "amount": 453.00,
      "category": "Бонусы",
      "description": "Кешбэк за обычные покупки"
    }
  ],
  "currency_rates": [
    {
      "currency": "USD",
      "rate": 73.21
    },
    {
      "currency": "EUR",
      "rate": 87.08
    }
  ],
  "stock_prices": [
    {
      "stock": "AAPL",
      "price": 150.12
    },
    {
      "stock": "AMZN",
      "price": 3173.18
    },
    {
      "stock": "GOOGL",
      "price": 2742.39
    },
    {
      "stock": "MSFT",
      "price": 296.71
    },
    {
      "stock": "TSLA",
      "price": 1007.08
    }
  ]
}


json_answer = json.dumps(data, ensure_ascii=False)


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
                url = f"https://financialmodelingprep.com/stable/profile?symbol={stock_symbol}&apikey={API_KEY_1}"

                response = requests.get(url)
                response.raise_for_status()  # Проверка на ошибки HTTP (4xx, 5xx)
                data = response.json()
                rate = data[0]['price']
                print(f"{stock_symbol} = {rate}USD.")
            except requests.exceptions.RequestException as e:
                print(f"Ошибка сети при получении данных по {stock_symbol}: {e}")
            except json.JSONDecodeError:
                print(f"Ошибка декодирования JSON при получении данных по {stock_symbol}.")
            except Exception as e:
                print(f"Непредвиденная ошибка при получении данных по {stock_symbol}: {e}")
