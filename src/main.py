from src.utils import excel_to_python, find_dictionaries_in_date_range, info_card, top_5, get_time_day
from src.reports import load_financial_data


def main():
    print(get_time_day())
    input_data = input("Введите дату в таком формате YYYY-MM-DD HH:MM:SS ")
    start_data = input_data[:8] + "01 " + input_data[11:]
    end_data = input_data

    excel_file = '../data/operations.xlsx'
    data_frame = excel_to_python(excel_file)

    data_filtr = find_dictionaries_in_date_range(data_frame, start_data, end_data)
    information_card = info_card(data_filtr)
    top_5(data_filtr)
    load_financial_data()


    return information_card


if __name__ == "__main__":main()

#      2021-12-03 20:20:21