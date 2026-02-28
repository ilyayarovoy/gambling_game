import json
import random


class Casino:

    def __init__(self, name):
        self.name = name
        self.balance = None

    def get_all_users_and_add_new_balance(self):


        current_user_list = []

# ______________________Получаем всех юзеров_____________________________________________
        with open("users.json", "r", encoding="UTF-8", ) as file:
            users_from_json = json.load(file)

            for user in users_from_json:
                if user["name"] == self.name:
                    self.balance = user["balance"]
                    new_balance = self.play_game_50_on_50()
                    current_user_list.append({"name": user["name"], "balance": new_balance})
                else:
                    current_user_list.append({"name": user["name"], "balance": user["balance"]})


        # ______________________Добавляем обратно в JSON_____________________________________________
        with open("users.json", "w", encoding="UTF-8", ) as file:
            json.dump(current_user_list, file)






    def play_game_50_on_50(self):
        while True:
            print(f"💶 Ваш баланс:"
                  f" {self.balance}")
            user_play = int(input("Введите число 1 или 2: \n "
                                    "Введите (0), чтобы закончить "))
            if user_play != 0:
                guess_number = random.randint(1, 2)
                if user_play == 1 or user_play == 2:
                    if user_play == guess_number:
                        self.balance *= 2
                        print(f"✅ Баланс: {self.balance}")
                    else:
                        self.balance /= 2
                        print(f"😫 Баланс: {self.balance}")
                else:
                    print("❌ введите 1 либо 2")
                    return
            else:
                print(f"Игра окончена. Ваш баланс {self.balance}")
                return self.balance