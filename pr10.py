import tkinter as tk
from tkinter import ttk, messagebox, filedialog, Menu


class Practice10App:
    def __init__(self, root):
        self.root = root
        self.root.title("Григорьев Тимофей ЗИТ-252")
        self.root.geometry("600x500")

        # Создаем Notebook (вкладки)
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # Создаем вкладки
        self.create_calculator_tab()
        self.create_checkbox_tab()
        self.create_text_tab()

        # Создаем меню
        self.create_menu()

    def create_menu(self):
        """Создание меню приложения"""
        menubar = Menu(self.root)
        self.root.config(menu=menubar)

        # Меню Файл
        file_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Файл", menu=file_menu)
        file_menu.add_command(label="О программе", command=self.show_about)
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.root.quit)

    def show_about(self):
        """Окно 'О программе'"""
        about_text = """Практическая работа №10
Создание GUI приложения

Автор: Григорьев Тимофей Андреевич

Приложение содержит:
1. Простой калькулятор (+, -, *, /)
2. Работу с чекбоксами
3. Работу с текстом (загрузка/сохранение файлов)"""
        messagebox.showinfo("О программе", about_text)

    def create_calculator_tab(self):
        """Первая вкладка: простой калькулятор"""
        self.calc_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.calc_frame, text="Калькулятор")

        # Заголовок
        title_label = tk.Label(self.calc_frame, text="ПРОСТОЙ КАЛЬКУЛЯТОР",
                               font=('Arial', 14, 'bold'))
        title_label.pack(pady=10)

        # Фрейм для ввода чисел
        input_frame = tk.Frame(self.calc_frame)
        input_frame.pack(pady=15)

        # Первое число
        tk.Label(input_frame, text="Первое число:").grid(row=0, column=0, padx=5, pady=5, sticky='e')
        self.num1_entry = tk.Entry(input_frame, width=20)
        self.num1_entry.grid(row=0, column=1, padx=5, pady=5)

        # Операция
        tk.Label(input_frame, text="Операция:").grid(row=1, column=0, padx=5, pady=5, sticky='e')
        self.operation_var = tk.StringVar(value="+")

        # Создаем фрейм для кнопок операций
        op_frame = tk.Frame(input_frame)
        op_frame.grid(row=1, column=1, padx=5, pady=5, sticky='w')

        # Кнопки операций
        operations = [("+", "+"), ("-", "-"), ("×", "*"), ("÷", "/")]
        for text, value in operations:
            tk.Radiobutton(op_frame, text=text, variable=self.operation_var,
                           value=value, indicatoron=0, width=3).pack(side='left', padx=2)

        # Второе число
        tk.Label(input_frame, text="Второе число:").grid(row=2, column=0, padx=5, pady=5, sticky='e')
        self.num2_entry = tk.Entry(input_frame, width=20)
        self.num2_entry.grid(row=2, column=1, padx=5, pady=5)

        # Кнопки вычисления и очистки
        button_frame = tk.Frame(self.calc_frame)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Вычислить", command=self.calculate,
                  bg='lightblue', width=15, font=('Arial', 10)).pack(side='left', padx=5)
        tk.Button(button_frame, text="Очистить", command=self.clear_calculator,
                  bg='lightgray', width=15, font=('Arial', 10)).pack(side='left', padx=5)

        # Поле результата
        result_frame = tk.LabelFrame(self.calc_frame, text="Результат")
        result_frame.pack(pady=15, padx=20, fill='both', expand=True)

        self.result_label = tk.Label(result_frame, text="", font=('Arial', 12),
                                     height=3, wraplength=400)
        self.result_label.pack(pady=10, padx=10)

        # История вычислений
        history_frame = tk.LabelFrame(self.calc_frame, text="История вычислений")
        history_frame.pack(pady=10, padx=20, fill='x')

        self.history_text = tk.Text(history_frame, height=5, width=50, state='disabled')
        scrollbar = ttk.Scrollbar(history_frame, command=self.history_text.yview)
        self.history_text.configure(yscrollcommand=scrollbar.set)

        self.history_text.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        scrollbar.pack(side='right', fill='y')

        # Инициализируем историю
        self.calculation_history = []

    def calculate(self):
        """Выполнение вычислений"""
        try:
            # Получаем значения из полей ввода
            num1_str = self.num1_entry.get().strip()
            num2_str = self.num2_entry.get().strip()
            operation = self.operation_var.get()

            # Проверяем, что поля не пустые
            if not num1_str or not num2_str:
                messagebox.showwarning("Предупреждение", "Введите оба числа!")
                return

            # Преобразуем строки в числа
            num1 = float(num1_str)
            num2 = float(num2_str)

            # Выполняем операцию
            if operation == "+":
                result = num1 + num2
                op_symbol = "+"
            elif operation == "-":
                result = num1 - num2
                op_symbol = "-"
            elif operation == "*":
                result = num1 * num2
                op_symbol = "×"
            elif operation == "/":
                if num2 == 0:
                    messagebox.showerror("Ошибка", "Деление на ноль невозможно!")
                    self.result_label.config(text=f"Ошибка: деление на ноль!", fg='red')
                    return
                result = num1 / num2
                op_symbol = "÷"
            else:
                messagebox.showerror("Ошибка", "Неизвестная операция!")
                return

            # Форматируем результат
            expression = f"{num1} {op_symbol} {num2}"

            # Округляем результат для красивого отображения
            if result.is_integer():
                result_str = f"{int(result)}"
            else:
                result_str = f"{result:.6f}".rstrip('0').rstrip('.')

            # Обновляем поле результата
            self.result_label.config(text=f"{expression} = {result_str}", fg='blue')

            # Добавляем в историю
            history_entry = f"{expression} = {result_str}"
            self.calculation_history.append(history_entry)

            # Обновляем историю (показываем последние 5 записей)
            self.history_text.config(state='normal')
            self.history_text.delete(1.0, tk.END)

            # Показываем историю в обратном порядке (последние сверху)
            for entry in reversed(self.calculation_history[-5:]):
                self.history_text.insert(1.0, entry + "\n")

            self.history_text.config(state='disabled')

            # Показываем всплывающее окно с результатом
            messagebox.showinfo("Результат", f"{expression}\n= {result_str}")

        except ValueError:
            messagebox.showerror("Ошибка", "Пожалуйста, введите корректные числа!")
            self.result_label.config(text="Ошибка: введите числа!", fg='red')
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {str(e)}")
            self.result_label.config(text="Ошибка вычисления!", fg='red')

    def clear_calculator(self):
        """Очистка калькулятора"""
        self.num1_entry.delete(0, tk.END)
        self.num2_entry.delete(0, tk.END)
        self.result_label.config(text="", fg='black')

    def create_checkbox_tab(self):
        """Вторая вкладка: чекбоксы"""
        self.checkbox_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.checkbox_frame, text="Чекбоксы")

        # Заголовок
        title_label = tk.Label(self.checkbox_frame, text="ВЫБЕРИТЕ ВАРИАНТЫ",
                               font=('Arial', 14, 'bold'))
        title_label.pack(pady=10)

        # Фрейм для чекбоксов
        checkbox_container = tk.Frame(self.checkbox_frame)
        checkbox_container.pack(pady=20)

        # Переменные для чекбоксов
        self.var1 = tk.BooleanVar()
        self.var2 = tk.BooleanVar()
        self.var3 = tk.BooleanVar()

        # Создаем чекбоксы
        self.cb1 = tk.Checkbutton(checkbox_container, text="Первый вариант",
                                  variable=self.var1, onvalue=True, offvalue=False,
                                  font=('Arial', 11))
        self.cb2 = tk.Checkbutton(checkbox_container, text="Второй вариант",
                                  variable=self.var2, onvalue=True, offvalue=False,
                                  font=('Arial', 11))
        self.cb3 = tk.Checkbutton(checkbox_container, text="Третий вариант",
                                  variable=self.var3, onvalue=True, offvalue=False,
                                  font=('Arial', 11))

        self.cb1.pack(pady=8)
        self.cb2.pack(pady=8)
        self.cb3.pack(pady=8)

        # Кнопки
        button_frame = tk.Frame(self.checkbox_frame)
        button_frame.pack(pady=20)

        tk.Button(button_frame, text="Показать выбор", command=self.show_checkbox_selection,
                  bg='lightgreen', width=15).pack(side='left', padx=5)
        tk.Button(button_frame, text="Сбросить выбор", command=self.reset_checkboxes,
                  bg='lightyellow', width=15).pack(side='left', padx=5)

        # Поле для вывода информации
        self.checkbox_result = tk.Label(self.checkbox_frame, text="",
                                        font=('Arial', 10), height=4,
                                        wraplength=400, justify='left')
        self.checkbox_result.pack(pady=10)

    def show_checkbox_selection(self):
        """Обработчик нажатия кнопки для чекбоксов"""
        selected = []

        if self.var1.get():
            selected.append("первый")
        if self.var2.get():
            selected.append("второй")
        if self.var3.get():
            selected.append("третий")

        if selected:
            if len(selected) == 1:
                message = f"Вы выбрали {selected[0]} вариант"
                result_text = f"Выбран вариант: {selected[0]}"
            else:
                message = f"Вы выбрали варианты: {', '.join(selected)}"
                result_text = f"Выбраны варианты: {', '.join(selected)}"
        else:
            message = "Вы ничего не выбрали"
            result_text = "Вы ничего не выбрали"

        # Показываем всплывающее окно
        messagebox.showinfo("Ваш выбор", message)

        # Также выводим в текстовое поле
        self.checkbox_result.config(text=result_text)

    def reset_checkboxes(self):
        """Сброс всех чекбоксов"""
        self.var1.set(False)
        self.var2.set(False)
        self.var3.set(False)
        self.checkbox_result.config(text="Выбор сброшен")

    def create_text_tab(self):
        """Третья вкладка: работа с текстом"""
        self.text_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.text_frame, text="Текст")

        # Заголовок
        title_label = tk.Label(self.text_frame, text="РАБОТА С ТЕКСТОМ",
                               font=('Arial', 14, 'bold'))
        title_label.pack(pady=10)

        # Панель инструментов
        toolbar = tk.Frame(self.text_frame)
        toolbar.pack(fill='x', padx=10, pady=5)

        # Кнопки
        tk.Button(toolbar, text="Загрузить файл", command=self.load_text_file,
                  bg='lightblue').pack(side='left', padx=5)
        tk.Button(toolbar, text="Сохранить файл", command=self.save_text_file,
                  bg='lightgreen').pack(side='left', padx=5)
        tk.Button(toolbar, text="Очистить", command=self.clear_text,
                  bg='lightgray').pack(side='left', padx=5)

        # Текстовое поле
        text_container = tk.Frame(self.text_frame)
        text_container.pack(fill='both', expand=True, padx=10, pady=5)

        self.text_editor = tk.Text(text_container, height=15, width=60, wrap='word')
        text_scrollbar = ttk.Scrollbar(text_container, command=self.text_editor.yview)
        self.text_editor.configure(yscrollcommand=text_scrollbar.set)

        self.text_editor.pack(side='left', fill='both', expand=True)
        text_scrollbar.pack(side='right', fill='y')

        # Статистика
        stats_frame = tk.LabelFrame(self.text_frame, text="Статистика текста")
        stats_frame.pack(fill='x', padx=10, pady=10)

        self.stats_label = tk.Label(stats_frame, text="Символов: 0 | Слов: 0 | Строк: 0")
        self.stats_label.pack(pady=5)

        # Привязываем обновление статистики
        self.text_editor.bind('<KeyRelease>', self.update_stats)

    def load_text_file(self):
        """Загрузка текста из файла"""
        file_path = filedialog.askopenfilename(
            title="Выберите текстовый файл",
            filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")]
        )

        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                    self.text_editor.delete(1.0, tk.END)
                    self.text_editor.insert(1.0, content)
                    self.update_stats()
                    messagebox.showinfo("Успех", f"Файл загружен:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось загрузить файл:\n{str(e)}")

    def save_text_file(self):
        """Сохранение текста в файл"""
        file_path = filedialog.asksaveasfilename(
            title="Сохранить текст",
            defaultextension=".txt",
            filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")]
        )

        if file_path:
            try:
                content = self.text_editor.get(1.0, tk.END)
                with open(file_path, 'w', encoding='utf-8') as file:
                    file.write(content)
                messagebox.showinfo("Успех", f"Файл сохранен:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось сохранить файл:\n{str(e)}")

    def clear_text(self):
        """Очистка текстового поля"""
        self.text_editor.delete(1.0, tk.END)
        self.update_stats()

    def update_stats(self, event=None):
        """Обновление статистики текста"""
        content = self.text_editor.get(1.0, tk.END)

        chars = len(content) - 1  # -1 для учета символа новой строки в конце
        words = len(content.split())
        lines = content.count('\n')

        self.stats_label.config(text=f"Символов: {chars} | Слов: {words} | Строк: {lines}")


def main():
    root = tk.Tk()
    app = Practice10App(root)
    root.mainloop()


if __name__ == "__main__":
    main()