class User:
    count = 0

    def __init__(self, name, login, password, score):
        self.name = name
        self.login = login
        self.password = password
        self.score = score
        # Увеличиваем счетчик только для обычных пользователей
        if type(self) is User:
            User.count += 1

    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self, value):
        self.__name = value

    @property
    def login(self):
        return self.__login
    
    @login.setter
    def login(self, value):
        # Проверяем, было ли уже установлено значение
        if hasattr(self, '_User__login'):
            print("Невозможно изменить логин!")
        else:
            self.__login = value

    @property
    def password(self):
        return '*' * len(self.__password)
    
    @password.setter
    def password(self, value):
        self.__password = value

    def show_info(self):
        print(f"Name: {self.name}, Login: {self.login}")

    # Перегрузка операторов сравнения (сравниваем по score)
    def __lt__(self, other):
        return self.score < other.score

    def __gt__(self, other):
        return self.score > other.score

    def __eq__(self, other):
        return self.score == other.score

    # Обработка несуществующих свойств
    def __getattr__(self, item):
        return f"Неизвестное свойство {item}"

    def __setattr__(self, key, value):
        # Список разрешенных атрибутов
        allowed = ['name', 'login', 'password', 'score', 'role', 
                  '_User__name', '_User__login', '_User__password', '_User__score', '_SuperUser__role']
        if key in allowed:
            super().__setattr__(key, value)
        else:
            print(f"Неизвестное свойство {key}")

class SuperUser(User):
    count = 0

    def __init__(self, name, login, password, role, score):
        super().__init__(name, login, password, score)
        self.role = role
        SuperUser.count += 1

# --- ТЕСТИРОВАНИЕ (как в задании) ---

user1 = User('Paul McCartney', 'paul', '1234', 3)
user2 = User('George Harrison', 'george', '5678', 2)
user3 = User('Richard Starkey', 'ringo', '8523', 3)
admin = SuperUser('John Lennon', 'john', '0000', 'admin', 5)

print("-" * 20)
user1.show_info()
admin.show_info()

print("-" * 20)
users = User.count
admins = SuperUser.count
print(f"Всего обычных пользователей: {users}")
print(f"Всего супер-пользователей: {admins}")

print("-" * 20)
print(user1 < user2)
print(admin > user3)
print(user1 == user3)

print("-" * 20)
user3.name = 'Ringo Starr'
user1.password = 'Pa$$w@rd'
print(user3.name)
print(user2.password)
print(user2.login)

user2.login = 'geo'
print(user1.grade)
admin.grade = 10