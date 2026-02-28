import json

class Users:

    def __init__(self, username):
        self.username = username
        self.balance = 0


    def add_new_user(self):

# ______________________Получаем всех юзеров_____________________________________________
        current_user_list = []
        with open("users.json", "r", encoding="UTF-8", ) as file:
            users_from_json = json.load(file)
            for user in users_from_json:
                current_user_list.append(user['name'])

        if self.username not in current_user_list:
            users_from_json.append({"name": self.username, "balance": self.balance})

#______________________Добавляем обратно в JSON_____________________________________________
        with open("users.json", "w", encoding="UTF-8", ) as file:
            json.dump(users_from_json, file)
# __________________________________________________________________________________________

    def user_balance(self):
        with open("users.json", "r", encoding="UTF-8", ) as file:
            users_from_json = json.load(file)
            for user in users_from_json:
                if self.username == user["name"]:
                    balance = user["balance"]

        print(f"💶 Ваш баланс: {balance}")

    def deposit(self):
        deposit_amount = int(input("💶 Введите сумму для пополнения: "))
# ______________________Получаем всех юзеров_____________________________________________
        current_user_list = []
        with open("users.json", "r", encoding="UTF-8", ) as file:
            users_from_json = json.load(file)

# ______________________Обновляем новый список сновыми данными_____________________________________________
        for user in users_from_json:
            if user["name"] == self.username:
                current_balance = user["balance"]
                self.balance = current_balance + deposit_amount
                current_user_list.append({"name": self.username, "balance": self.balance})
            else:
                current_user_list.append({"name": user["name"], "balance": user["balance"]})


# ______________________Добавляем обратно в JSON_____________________________________________
        with open("users.json", "w", encoding="UTF-8", ) as file:
            json.dump(current_user_list, file)

# __________________________________________________________________________________________
        print(f"✅ Депозит зачислен. Баланс: {self.balance}")

    def withdraw(self):

        withdraw_amount = int(input("💶 Введите сумму для вывода: "))

        # ______________________Получаем всех юзеров_____________________________________________
        current_user_list = []
        with open("users.json", "r", encoding="UTF-8", ) as file:
            users_from_json = json.load(file)

        # ______________________Обновляем новый список сновыми данными_____________________________________________
        for user in users_from_json:
            if user["name"] == self.username:
                current_balance = user["balance"]
                if current_balance < withdraw_amount:
                    print("❌ Сумма для вывода превышает баланс, введите другую сумму")
                    return
                self.balance = current_balance - withdraw_amount
                current_user_list.append({"name": self.username, "balance": self.balance})
            else:
                current_user_list.append({"name": user["name"], "balance": user["balance"]})

        # ______________________Добавляем обратно в JSON_____________________________________________
        with open("users.json", "w", encoding="UTF-8", ) as file:
            json.dump(current_user_list, file)

        print(f"✅ Деньги выведены. Баланс: {self.balance}")


# __________________________________________________________________________________________