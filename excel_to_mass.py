import xlrd

# Открываем .xls файл (используем сырую строку для пути)
file_path = r'C:\Users\Ruslan.Osipov\PycharmProjects\PamParam\ModbusMapReport (1).xls'

try:
    # Открываем workbook
    workbook = xlrd.open_workbook(file_path)

    # Получаем список всех листов
    print(f"Количество листов: {workbook.nsheets}")
    print(f"Названия листов: {workbook.sheet_names()}")
    print("-" * 50)

    # Работаем с первым листом (индекс 0)
    sheet = workbook.sheet_by_index(0)
    # Или можно обратиться по имени:
    # sheet = workbook.sheet_by_name('Лист1')

    print(f"Имя листа: {sheet.name}")
    print(f"Строк: {sheet.nrows}")
    print(f"Колонок: {sheet.ncols}")

    # Читаем все данные построчно
    for row_idx in range(sheet.nrows):
        row_values = []
        for col_idx in range(sheet.ncols):
            cell_value = sheet.cell_value(row_idx, col_idx)
            if cell_value[-1][-2:-1]
                #написать, чтобы если _1, то он ее записывал.
            row_values.append(cell_value)
        print(f"Строка {row_idx}: {row_values}")

except FileNotFoundError:
    print(f"Файл не найден: {file_path}")
except Exception as e:
    print(f"Ошибка при чтении файла: {e}")