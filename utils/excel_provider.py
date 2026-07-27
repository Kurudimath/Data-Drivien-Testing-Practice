from openpyxl import load_workbook


class ExcelProvider:

    def __init__(self, file_path):
        self.workbook = load_workbook(file_path)
        self.sheet = self.workbook["LoginData"]

    def get_test_data(self):
        data = []

        rows = list(self.sheet.iter_rows(values_only=True))
        headers = rows[0]

        for row in rows[1:]:
            data.append(dict(zip(headers, row)))

        return data