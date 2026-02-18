from src.reports import report_decorator


def test_report_decorator_default_filename():
    @report_decorator()
    def generate_report_default():
        return "Это отчет с именем по умолчанию."

    generate_report_default()

    # Проверяем, что файл был создан с правильным именем
    expected_filename = "generate_report_default.txt"
    with open(expected_filename, "r", encoding="utf-8") as f:
        content = f.read()

    assert content == "Это отчет с именем по умолчанию."


def test_report_decorator_custom_filename():
    @report_decorator(filename="my_custom_report")
    def generate_report_custom():
        return "Это отчет с пользовательским именем."

    generate_report_custom()

    # Проверяем, что файл был создан с правильным именем
    expected_filename = "my_custom_report.txt"
    with open(expected_filename, "r", encoding="utf-8") as f:
        content = f.read()

    assert content == "Это отчет с пользовательским именем."
