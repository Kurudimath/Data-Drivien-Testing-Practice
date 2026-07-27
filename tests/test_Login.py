import pytest
from utils.excel_provider import ExcelProvider

excel = ExcelProvider("data/DDT_Practice.xlsx")
test_data = excel.get_test_data()


@pytest.mark.parametrize("data", test_data)
def test_login(data):
    print(data["Username"])
    print(data["Password"])
    print(data["ExpectedResult"])

# to run in terminal
# py -m pytest tests/test_Login.py -v