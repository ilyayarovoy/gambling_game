from users import Users
from casino import Casino




def main():
    print("Добро пожаловать в игру")
    user_name = input("Введите ваше имя: ")

    user = Users(username=user_name)
    user.add_new_user()
    while True:
        try:
            user_choose = int(input("Выберите дейтвие: \n"
                                    "1. 📄 Меню \n"
                                    "2. 🎰 Игры \n"))

            if user_choose == 1:
                user_choose_menu = int(input("Выберите дейтвие: \n"
                                             "1. 💶 Мой баланс  \n"
                                             "2. ➕ Пополнить баланс \n"
                                             "3. ➖ Вывести средства \n"))
                if user_choose_menu == 1:
                    user.user_balance()
                elif user_choose_menu == 2:
                    user.deposit()
                elif user_choose_menu == 3:
                    user.withdraw()

            elif user_choose == 2:
                game = Casino(name=user_name)
                user_choose_game = int(input("Выберите дейтвие: \n"
                                             "1. 🎰 50/50  \n"))
                if user_choose_game == 1:
                    game.get_all_users_and_add_new_balance()


        except ValueError:
            print("❌ Ошибка! Выбор необходимо делать цифрами (1,2,3)")

if __name__ == "__main__":
    main()



