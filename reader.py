from pathlib import Path

from openpyxl import load_workbook


def read_excel(file_path: str | Path, sheet_name: str | None = None) -> list[list[object]]:
    workbook = load_workbook(filename=file_path, data_only=True, read_only=True)
    sheet = workbook[sheet_name] if sheet_name else workbook.active
    return [list(row) for row in sheet.iter_rows(values_only=True)]


# if __name__ == "__main__":
#     excel_file = Path(__file__).parent / "Data" / "Product-Sales-Region.xlsx"
#     rows = read_excel(excel_file)

#     for row in rows[:6]:
#         print(row)