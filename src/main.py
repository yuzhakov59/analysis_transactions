import json

from src.utils import excel_to_python, find_dictionaries_in_date_range, info_card, top_5, get_time_day
from src.views import stocks_display, currencies_display
from src.services import process_bank_search
from src.reports import expenses_category


def main():
    time_day = get_time_day()
    answer = {"greeting": time_day,
              "cards": [],
              "top_transactions": [],
              "currency_rates": [],
              "stock_prices": []
              }

    print(time_day)
    input_data = input("Введите дату в таком формате YYYY-MM-DD HH:MM:SS ")
    start_data = input_data[:8] + "01 " + input_data[11:]
    end_data = input_data

    excel_file = '../data/operations.xlsx'
    data_frame = excel_to_python(excel_file)

    data_filtr = find_dictionaries_in_date_range(data_frame, start_data, end_data)
    information_card = info_card(data_filtr)
    answer["cards"] = information_card
    answer["top_transactions"] = top_5(data_filtr)
    answer["currency_rates"] = currencies_display()
    answer["stock_prices"] = stocks_display()
    json_answer = json.dumps(answer, ensure_ascii=False)

    request_from_user = input("Введите строку для поиска в описании или категории ")
    json_request_from_user = json.dumps(process_bank_search(data_filtr, request_from_user), ensure_ascii=False)

    entering_date = input("траты по заданной категории за последние три месяца. Введите дату: YYYY-MM-DD HH:MM:SS ")
    category_name = input("Введите название категории для поиска ")
    json_category = json.dumps(expenses_category(data_frame, category_name, entering_date), ensure_ascii=False)

    return json_answer, json_request_from_user, json_category


if __name__ == "__main__":
    main()
