# Класс Hotel с приватными списками __customers, __bookings.
# Методы:
# − создать бронирование,
# − @classmethod — вывести количество активных бронирований,
# − @staticmethod — проверить корректность даты заезда.
import datetime
from curses.ascii import isdigit
from os.path import isdevdrive


class Hotel:

    __customers=[]
    __bookings=[]

    def __init__(self, name, room, date):
        self._name = name
        self._room=room
        self._date= date

        if not Hotel.is_valid_date(date):
            raise ValueError(f"Некоректная дата: {date}")

        if not Hotel.is_valid_room(room):
            raise ValueError(f"Некоренктный номер: {room}")

        if not Hotel.is_valid_name(name):
            raise ValueError(f"Некоректное имя: {name}")

        Hotel.__customers.append(self._name)
        Hotel.__bookings.append(self)

    @classmethod
    def get_total_bookings(cls):
        return len(cls.__bookings)

    @classmethod
    def get_total_customers(cls):
        return len(cls.__customers)

    def __str__(self):
        return f"Имя клиента: {self._name}, номер: {self._room}, дата въезда: {self._date}"

    # Проверка даты чтобы она была больше или равна сегодняшней
    @staticmethod
    def is_valid_date(date):
        return "." in date and date >= datetime.date.today().strftime("%d.%m.%Y")

    #Проверка комнаты чтобы это было положительным числом
    @staticmethod
    def is_valid_room(room):
        return isdigit() in room

    @staticmethod
    def is_valid_name(name):
        testName=list(filter(None, name.strip().split()))
        return len(testName) >= 2

def add_cust():
    stop = {"break", "exit", "stop", "стоп", "выход"}
    print('Здравствуйте, вас привествует скрипт для ввода данных клиентов!\nДля завершения ввода наберите "break, exit, stop, стоп, выход"')
    while True:
        name=input('Введите имя клиента: ')
        room=input('Введите номер в который клиент хочет заселиться: ')
        data=input('Введите дату в которую клиент хочет заселиться или нажмите "Enter" если клиент хочет заселиться сегодня: ')

        if name.lower() in stop:
            print("Спасибо, что выбираете нас!\nПриятного дня!")
            break
        if data == " ":
            data=datetime.date.today().strftime("%d.%m.%Y")
        try:
            booking = Hotel(name, room, data)
            print('Броннирование успешно создано: ', booking)
        except ValueError as e:
            print("Ошибка:", e)
try:
    b1=Hotel('Федотов Даниил', '13','12.10.2025') #Неправильная дата
except ValueError as e:
    print("Ошибка:", e)

try:
    b2 = Hotel('Русакович Данил', '14', '24.10.2025')
except ValueError as e:
    print("Ошибка:", e)

add_cust()

print("Всего клиентов: ",Hotel.get_total_customers())
print("Всего броней: ", Hotel.get_total_bookings())