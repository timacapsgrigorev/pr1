def variant10_file():

    # 1. ЧТЕНИЕ ИЗ ФАЙЛА
    input_filename = "GrigorejvTA-ZIT-252_vvod.txt"
    output_filename = "GrigorejvTA-ZIT-252_vvod.txt"

    try:
        with open(input_filename, 'r', encoding='utf-8') as file:
            # Читаем размеры матрицы
            first_line = file.readline().strip()
            if not first_line:
                print("Файл пуст!")
                return

            m, n = map(int, first_line.split())

            # Читаем матрицу
            matrix = []
            for _ in range(m):
                line = file.readline().strip()
                if not line:
                    print("Недостаточно данных в файле!")
                    return

                row = list(map(int, line.split()))
                if len(row) != n:
                    print(f"Ошибка: в строке должно быть {n} элементов!")
                    return

                matrix.append(row)

    except FileNotFoundError:
        print(f"Ошибка: файл '{input_filename}' не найден!")
        return
    except ValueError as e:
        print(f"Ошибка в формате данных: {e}")
        return

    # 2. ВЫЧИСЛЕНИЯ

    def is_ordered(row):
        """Проверяет, упорядочена ли строка по возрастанию или убыванию"""
        is_asc = all(row[i] <= row[i + 1] for i in range(len(row) - 1))
        is_desc = all(row[i] >= row[i + 1] for i in range(len(row) - 1))
        return is_asc or is_desc

    # Находим упорядоченные строки
    ordered_rows_indices = []
    ordered_rows_values = []

    for i, row in enumerate(matrix):
        if is_ordered(row):
            ordered_rows_indices.append(i)
            ordered_rows_values.append(row)

    # Находим максимальный элемент в упорядоченных строках
    max_element = None
    max_position = None

    if ordered_rows_indices:
        for i in ordered_rows_indices:
            for j in range(n):
                element = matrix[i][j]
                if max_element is None or element > max_element:
                    max_element = element
                    max_position = (i, j)

    # 3. ЗАПИСЬ РЕЗУЛЬТАТОВ В ФАЙЛ
    with open(output_filename, 'w', encoding='utf-8') as file:
        file.write("=" * 60 + "\n")
        file.write("ПРАКТИЧЕСКАЯ РАБОТА №9 - ВАРИАНТ 10\n")
        file.write("Максимальный элемент в упорядоченных строках матрицы\n")
        file.write("=" * 60 + "\n\n")

        # Исходные данные
        file.write("ИСХОДНЫЕ ДАННЫЕ:\n")
        file.write(f"Размер матрицы: {m} строк × {n} столбцов\n\n")

        file.write("Матрица:\n")
        file.write("-" * (n * 6) + "\n")
        for i, row in enumerate(matrix):
            for element in row:
                file.write(f"{element:6}")
            file.write(f"   <- строка {i}\n")
        file.write("-" * (n * 6) + "\n\n")

        # Проверка упорядоченности строк
        file.write("ПРОВЕРКА УПОРЯДОЧЕННОСТИ СТРОК:\n")
        for i, row in enumerate(matrix):
            is_asc = all(row[j] <= row[j + 1] for j in range(len(row) - 1))
            is_desc = all(row[j] >= row[j + 1] for j in range(len(row) - 1))

            if is_asc:
                file.write(f"  Строка {i}: УПОРЯДОЧЕНА ПО ВОЗРАСТАНИЮ ✓\n")
            elif is_desc:
                file.write(f"  Строка {i}: УПОРЯДОЧЕНА ПО УБЫВАНИЮ ✓\n")
            else:
                file.write(f"  Строка {i}: НЕ УПОРЯДОЧЕНА ✗\n")

        # Результаты
        file.write("\n" + "=" * 60 + "\n")
        file.write("РЕЗУЛЬТАТЫ:\n")

        if ordered_rows_indices:
            file.write(f"Упорядоченные строки: {ordered_rows_indices}\n")
            file.write(f"Количество упорядоченных строк: {len(ordered_rows_indices)}\n\n")

            file.write("Элементы упорядоченных строк:\n")
            for idx in ordered_rows_indices:
                file.write(f"  Строка {idx}: {matrix[idx]}\n")

            file.write(f"\nМаксимальный элемент в упорядоченных строках: {max_element}\n")
            file.write(f"Позиция: строка {max_position[0]}, столбец {max_position[1]}\n")

            # Дополнительная информация
            file.write("\nДополнительная информация:\n")
            file.write(f"Значение: A[{max_position[0]}][{max_position[1]}] = {max_element}\n")

            # Находим все вхождения максимального элемента
            file.write("\nВсе вхождения максимального элемента в упорядоченных строках:\n")
            count_max = 0
            for idx in ordered_rows_indices:
                for j in range(n):
                    if matrix[idx][j] == max_element:
                        file.write(f"  A[{idx}][{j}] = {max_element}\n")
                        count_max += 1
            file.write(f"Всего: {count_max} вхождений\n")
        else:
            file.write("В матрице нет упорядоченных строк!\n")

        file.write("\n" + "=" * 60 + "\n")
        file.write(f"Программа завершена. Результаты сохранены в файл: {output_filename}\n")

    print(f"Результаты успешно записаны в файл '{output_filename}'")

    # 4. ВЫВОД НА ЭКРАН ДЛЯ ПРОВЕРКИ
    print("\n" + "=" * 60)
    print("Краткие результаты:")
    print(f"Прочитана матрица {m}x{n}")

    if ordered_rows_indices:
        print(f"Упорядоченные строки: {ordered_rows_indices}")
        print(f"Максимальный элемент: {max_element}")
        print(f"Позиция: строка {max_position[0]}, столбец {max_position[1]}")
    else:
        print("Упорядоченных строк не найдено")

    print(f"\nПодробные результаты в файле: {output_filename}")


if __name__ == "__main__":
    variant10_file()