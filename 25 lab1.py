# Создать класс Conference, который хранит участников. Реализовать методы для добавления участника и просмотра всех участников.
class Conference:
    #Инициализатор
    def __init__(self, name):
        self.name = name
        self.users = []
    # Метод для добавление участников
    def addUser(self,user_name):
        self.users.append(user_name)
        return self.users
    
    # Метод для вывода участников
    def infoConf(self):
        for self.name in self.users:
            print(f"Участники в конфиренции {self.name}")

# Стоп слова для прекращения ввода участников
stop = {"break", "exit", "stop", "стоп", "выход"}

# Ввод названия конфиренции
conf1=Conference(input('Напишите название конфиренции: '))

print ('Сейчас вы начнете записывать имена участников конфиренции чтобы остановить запись наберите "break", "exit", "stop", "стоп", "выход" ')

# Цикл для добавления участников
while True:
    name=input('Введите имя участника: ')
    if name.lower().strip() in stop:
        break
    else:
        conf1.addUser(name)

# Вызов метода для вывода участников
conf1.infoConf()