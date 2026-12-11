import tkinter as tk
from tkinter import messagebox
from api.courier_api import CourierAPI
from models.all_models import User

class AuthorizationWindow(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Вход")
        self.geometry("400x300")
        x = (self.winfo_screenwidth() - 200) // 2
        y = (self.winfo_screenheight() - 200) // 2
        self.geometry(f"+{x}+{y}")
        self.resizable(False, False)

        #& ПОЛЕ ЛОГИНА
        tk.Label(self, text="Логин:").pack(pady=(70, 5))
        self.entry_login = tk.Entry(self)
        self.entry_login.pack()

        #& ПОЛЕ ПАРОЛЯ
        tk.Label(self, text="Пароль:").pack(pady=5)
        self.entry_password = tk.Entry(self, show="♡")
        self.entry_password.pack()

        #& КНОПКА ВВОДА
        tk.Button(self, text="Войти", command=self.login).pack(pady=20)

    #& АВТОРИЗАЦИЯ
    def login(self):
        login = self.entry_login.get().strip()
        password = self.entry_password.get().strip()

        #& проверка заполнения полей
        if not login or not password:
            messagebox.showwarning("Внимание", "Заполните все поля", parent=self)
            return

        #& отправка данных на сервер и проверка ответа
        result = CourierAPI.login(login, password)
        if not result.get("success"):
            messagebox.showerror("Ошибка авторизации", result.get("message", "Не удалось войти"), parent=self)
            return

        #& создаем объект пользователя
        user = User(
            user_id=result["user_id"],
            fio=result["fio"],
            role=result["role"]
        )
        messagebox.showinfo("Авторизация", f"Вы зашли как {user.fio}\nРоль: {user.role}", parent=self)
        self.open_window(user)

#& ОТКРЫТИЕ СЛЕДУЮЩЕГО ОКНА
    def open_window(self, user):
        self.withdraw()
        if user.role == "админ":
            from views.admin_window import AdminWindow
            AdminWindow(self, user)
        elif user.role == "курьер":
            from views.courier_window import CourierWindow
            CourierWindow(self, user)
        elif user.role == "клиент":
            from views.client_window import ClientWindow
            ClientWindow(self, user)
        else:
            messagebox.showerror(
                "Ошибка",
                "Неизвестная роль пользователя",
                parent=self
            )
            self.deiconify()