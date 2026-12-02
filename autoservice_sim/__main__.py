import random
import sqlite3
from pathlib import Path
from tkinter import *
from tkinter import messagebox

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "avtoservis_users.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS "users" (
            "id" INTEGER NOT NULL,
            "login" TEXT NOT NULL,
            "password" TEXT NOT NULL,
            PRIMARY KEY("id" AUTOINCREMENT)
        )
        """
    )
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        users_data = [
            ("master1", "pas1"),
            ("master2", "pas2"),
            ("admin", "root"),
            ("manager", "man123"),
            ("master3", "pas3"),
        ]
        cursor.executemany(
            "INSERT INTO users (login, password) VALUES (?, ?)",
            users_data,
        )
    conn.commit()
    conn.close()


class connect_db:

    def __init__(self, db_name):
        self.db_name = db_name
        self.connector = sqlite3.connect(self.db_name)
        self.cursor = self.connector.cursor()

    def select_sql(self, sql_txt):
        self.sql_txt = sql_txt
        return self.cursor.execute(self.sql_txt)

    def close_db(self):
        self.connector.commit()
        self.cursor.close()
        self.connector.close()


class my_label:

    def __init__(self, text, font, bg, x, y, master=None):
        self.label = Label(master=master, text=text, font=font, bg=bg)
        self.label.place(x=x, y=y)


class my_entry:

    def __init__(self, font, x, y, width, mask, master=None):
        self.value = StringVar()
        if mask == True:
            show = "*"
        else:
            show = ""
        self.entry = Entry(
            master=master, textvariable=self.value, font=font, show=show
        )
        self.entry.place(x=x, y=y, width=width)


class my_check_button:

    def __init__(self, text, font, bg, x, y, master=None):
        self.check_button = Checkbutton(
            master=master,
            text=text,
            font=font,
            bg=bg,
            state="disabled",
            disabledforeground="black",
        )
        self.check_button.place(x=x, y=y)

    def set_state(self):
        self.check_button.configure(disabledforeground="green")
        self.check_button.select()


class my_button:

    def __init__(self, text, font, x, y, width, window, command):
        self.window = window
        self.command = command
        self.open = False

        self.button = Button(
            master=self.window.window,
            text=text,
            font=font,
            activebackground="blue",
            activeforeground="white",
        )
        self.button.place(x=x, y=y, width=width)
        self.button.bind("<Button-1>", lambda event: self.click(self.command))

    def click(self, command):
        if command == "enter":
            self.enter()
        elif command == "show":
            self.show()

    def show(self):
        if self.window.entry_password_entry.cget("show") == "":
            self.window.entry_password_entry.config(show="*")
        else:
            self.window.entry_password_entry.config(show="")

    def enter(self):
        self.value_login = self.window.entry_login.value.get()
        self.value_pass = self.window.entry_password.value.get()
        self.db = connect_db(DB_PATH)
        self.sql = self.db.select_sql("SELECT * from users")
        self.open = False
        for row in self.sql:
            self.db_login = row[1]
            self.db_pass = row[2]
            if self.value_login == self.db_login and self.value_pass == self.db_pass:
                self.open = True
                break
        self.db.close_db()

        if self.open:
            messagebox.showinfo("Внимание!", "Доступ разрешен")
            self.window.destroy_main_window()
            self.work_window = my_window("Сервисный центр", "800x800")
            self.work_window.canva_for_work_window()
            self.work_window.widget_for_work_window()
            self.work_window.visible_window()
        else:
            messagebox.showerror("Внимание!", "Не верный логин или пароль")


class my_window:

    def __init__(self, title, size):
        self.window = Tk()
        self.window.geometry(size)
        self.window.resizable(False, False)
        self.window.title(title)
        self.window.configure(bg="lightblue")
        self.kol_avto = 0
        self.servis_finish = False
        self.servis1_crossed = False
        self.servis2_crossed = False
        self.servis3_crossed = False
        self.servis4_crossed = False

    def visible_window(self):
        self.window.mainloop()

    def destroy_main_window(self):
        self.window.destroy()

    def widget_for_start_window(self):
        self.label_title = my_label("ВХОД", "Arial 20 bold", "lightblue", 150, 50, self.window)
        self.label_login = my_label("Логин:", "Arial 15", "lightblue", 50, 150, self.window)
        self.label_password = my_label("Пароль:", "Arial 15", "lightblue", 50, 200, self.window)

        self.entry_login = my_entry("Arial 15", 150, 150, 150, False, self.window)
        self.entry_password = my_entry("Arial 15", 150, 200, 150, True, self.window)
        self.entry_password_entry = self.entry_password.entry

        self.enter_btn = my_button("ВХОД", "Arial 15", 150, 300, 100, self, "enter")
        self.show_btn = my_button("☀", "Arial 12", 310, 200, 35, self, "show")

    def canva_for_work_window(self):
        self.canva = Canvas(self.window, width=800, height=800, bg="lightblue")
        self.canva.pack()
        self.work_place = self.canva.create_rectangle(
            500, 100, 650, 300, width=3, dash=(1, 1)
        )
        self.start_place = self.canva.create_rectangle(
            500, 590, 650, 790, width=3, dash=(1, 1)
        )
        self.txt_master = self.canva.create_text(
            600, 320, font="Arial 15", text="мастерская"
        )
        self.txt_garage = self.canva.create_text(
            600, 570, font="Arial 15", text="гараж"
        )
        self.txt_kol_avto = self.canva.create_text(
            150, 570, font="Arial 15", text="Количество машин: " + str(self.kol_avto)
        )
        self.txt_start = self.canva.create_text(
            400,
            450,
            font="Arial 20 bold",
            text="НАЖМИТЕ ДЛЯ НАЧАЛА РАБОТЫ",
            fill="red",
            activefill="green",
        )
        self.canva.tag_bind(
            self.txt_start,
            "<Button-1>",
            lambda event, tag=self.txt_start: self.start_work(),
        )

    def widget_for_work_window(self):
        self.label_title = my_label(
            "Сервисное обслуживание автомобиля", "Arial 20 bold", "lightblue", 150, 10, self.window
        )
        self.step1 = my_check_button(
            "Доставить машину в сервис", "Arial 15", "lightblue", 30, 100, self.window
        )
        self.step2 = my_check_button(
            "Провести полный осмотр", "Arial 15", "lightblue", 30, 150, self.window
        )
        self.step3 = my_check_button(
            "Помыть машину", "Arial 15", "lightblue", 30, 200, self.window
        )
        self.step4 = my_check_button(
            "Провести ремонт", "Arial 15", "lightblue", 30, 250, self.window
        )
        self.step5 = my_check_button(
            "Установить сигнализацию", "Arial 15", "lightblue", 30, 300, self.window
        )
        self.step6 = my_check_button(
            "Доставить машину в гараж", "Arial 15", "lightblue", 30, 350, self.window
        )
        self.info = my_label(
            "Что бы доставить машину"
            + "\n"
            + "из гаража в мастерскую и обратно"
            + "\n"
            + "воспользуйтесь стрелками на клавиатуре",
            "Arial 15",
            "lightblue",
            10,
            650,
            self.window,
        )

    def start_work(self):
        self.canva.delete(self.txt_start)

        self.car_list = [
            PhotoImage(file=BASE_DIR / "car1.png"),
            PhotoImage(file=BASE_DIR / "car2.png"),
            PhotoImage(file=BASE_DIR / "car3.png"),
            PhotoImage(file=BASE_DIR / "car4.png"),
            PhotoImage(file=BASE_DIR / "car5.png"),
            PhotoImage(file=BASE_DIR / "car6.png"),
            PhotoImage(file=BASE_DIR / "car7.png"),
            PhotoImage(file=BASE_DIR / "car8.png"),
        ]
        self.random_car = random.choice(self.car_list)

        self.servis1_img = PhotoImage(file=BASE_DIR / "s1.png")
        self.servis2_img = PhotoImage(file=BASE_DIR / "s2.png")
        self.servis3_img = PhotoImage(file=BASE_DIR / "s3.png")
        self.servis4_img = PhotoImage(file=BASE_DIR / "s4.png")

        self.car = self.canva.create_image(580, 690, image=self.random_car)

        self.canva.focus_set()
        self.canva.bind("<KeyPress>", self.move_car)

    def move_car(self, event):
        coords = self.canva.coords(self.car)

        if event.keysym == "Left":
            if coords[0] >= 500:
                self.canva.move(self.car, -20, 0)
            else:
                self.canva.move(self.car, 0, 0)
        elif event.keysym == "Right":
            if coords[0] <= 720:
                self.canva.move(self.car, 20, 0)
            else:
                self.canva.move(self.car, 0, 0)
        elif event.keysym == "Up":
            if coords[1] >= 160:
                self.canva.move(self.car, 0, -20)
            else:
                self.canva.move(self.car, 0, 0)
        elif event.keysym == "Down":
            if coords[1] <= 700:
                self.canva.move(self.car, 0, 20)
            else:
                self.canva.move(self.car, 0, 0)

        coords = self.canva.coords(self.car)

        if (
            580 <= coords[0] <= 610
            and 190 <= coords[1] <= 230
            and self.servis_finish == False
        ):
            messagebox.showinfo("Готово!", "Машина на месте!")
            self.step1.set_state()
            self.create_servis()
            self.canva.unbind("<KeyPress>")
        elif (
            560 <= coords[0] <= 610
            and 670 <= coords[1] <= 750
            and self.servis_finish == True
        ):
            messagebox.showinfo("Готово!", "Ремонт окончен!")
            self.step6.set_state()
            self.canva.unbind("<KeyPress>")
            self.kol_avto += 1
            self.canva.itemconfigure(
                self.txt_kol_avto, text="Количество машин: " + str(self.kol_avto)
            )
            self.otvet = messagebox.askyesno("Далее", "Готовы к следующей машине?")
            if self.otvet:
                self.reset_game()
            else:
                messagebox.showwarning(
                    "Окончание",
                    "Рабочий день окончен! всего машин: " + str(self.kol_avto),
                )
                self.destroy_main_window()

    def create_servis(self):
        self.servis1 = self.canva.create_image(400, 100, image=self.servis1_img)
        self.servis2 = self.canva.create_image(400, 250, image=self.servis2_img)
        self.servis3 = self.canva.create_image(750, 100, image=self.servis3_img)
        self.servis4 = self.canva.create_image(750, 250, image=self.servis4_img)

        self.canva.tag_bind(
            self.servis1, "<Button-1>", lambda event, tag=self.servis1: self.cross_servis(tag)
        )
        self.canva.tag_bind(
            self.servis2, "<Button-1>", lambda event, tag=self.servis2: self.cross_servis(tag)
        )
        self.canva.tag_bind(
            self.servis3, "<Button-1>", lambda event, tag=self.servis3: self.cross_servis(tag)
        )
        self.canva.tag_bind(
            self.servis4, "<Button-1>", lambda event, tag=self.servis4: self.cross_servis(tag)
        )

    def cross_servis(self, tag):
        if tag == self.servis1 and not self.servis1_crossed:
            messagebox.showinfo("Работа проведена!", "Был проведен полный осмотр!")
            x1, y1, x2, y2 = self.canva.bbox(self.servis1)
            self.canva.create_line(x1, y1, x2, y2, fill="red", width=5)
            self.servis1_crossed = True
            self.step2.set_state()
        elif tag == self.servis2 and not self.servis2_crossed:
            messagebox.showinfo("Работа проведена!", "Машина помыта!")
            x1, y1, x2, y2 = self.canva.bbox(self.servis2)
            self.canva.create_line(x1, y1, x2, y2, fill="red", width=5)
            self.servis2_crossed = True
            self.step3.set_state()
        elif tag == self.servis3 and not self.servis3_crossed:
            messagebox.showinfo("Работа проведена!", "Был проведен ремонт!")
            x1, y1, x2, y2 = self.canva.bbox(self.servis3)
            self.canva.create_line(x1, y1, x2, y2, fill="red", width=5)
            self.servis3_crossed = True
            self.step4.set_state()
        elif tag == self.servis4 and not self.servis4_crossed:
            messagebox.showinfo("Работа проведена!", "Сигнализация установлена!")
            x1, y1, x2, y2 = self.canva.bbox(self.servis4)
            self.canva.create_line(x1, y1, x2, y2, fill="red", width=5)
            self.servis4_crossed = True
            self.step5.set_state()

        if (
            self.servis4_crossed
            and self.servis3_crossed
            and self.servis2_crossed
            and self.servis1_crossed
        ):
            self.servis_finish = True
            self.canva.focus_set()
            self.canva.bind("<KeyPress>", self.move_car)

    def reset_game(self):
        self.servis_finish = False
        self.servis1_crossed = False
        self.servis2_crossed = False
        self.servis3_crossed = False
        self.servis4_crossed = False
        for widget in self.window.winfo_children():
            widget.destroy()
        self.canva_for_work_window()
        self.widget_for_work_window()


init_db()
start_window = my_window("ВХОД", "400x400")
start_window.widget_for_start_window()
start_window.visible_window()