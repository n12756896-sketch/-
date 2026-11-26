products = {
    "Iphone": {"price": 32000.99, "amount": 4},
    "MacBook Air": {"price": 54999.00, "amount": 3},
    "AirPods Pro": {"price": 8999.00, "amount": 8},
    "Apple Watch": {"price": 18999.00, "amount": 6},
    "iPad": {"price": 25999.00, "amount": 5},
}

cart = []
admin_password = "123"

total_price = lambda: sum(products[item]["price"] for item in cart)


def after_delete_menu():
    while True:
        choice = input(
            "Оплатити — 1, додати товар — 2, видалити товар — 3, "
            "переглянути кошик — 4, вийти — 0: "
        )

        if choice == "1":
            if not cart:
                print("Немає за що платити. Кошик порожній.")
                continue

            print(f"Разом: {total_price():.2f} грн")
            print("Дякуємо за покупку!")
            cart.clear()
            return

        elif choice == "2":
            product_to_cart = input("Введіть назву товару: ")

            if product_to_cart in products:
                if products[product_to_cart]["amount"] > 0:
                    cart.append(product_to_cart)
                    products[product_to_cart]["amount"] -= 1
                    print(f"{product_to_cart} додано до кошика.")
                else:
                    print("Товар закінчився.")
            else:
                print("Товар не знайдено.")

        elif choice == "3":
            if not cart:
                print("Немає чого видаляти. Кошик порожній.")
                continue

            print("Товари у вашому кошику:")

            for item in cart:
                print(f" - {item}")

            item_to_delete = input(
                "Введіть назву товару, який хочете видалити: "
            )

            if item_to_delete in cart:
                cart.remove(item_to_delete)
                products[item_to_delete]["amount"] += 1
                print(f"{item_to_delete} видалено з кошика.")
            else:
                print("Товар у кошику не знайдено.")

        elif choice == "4":
            if not cart:
                print("Ваш кошик порожній.")
            else:
                print("Товари у вашому кошику:")

                for item in cart:
                    print(
                        f" - {item}: "
                        f"{products[item]['price']:.2f} грн"
                    )

                print(f"Разом: {total_price():.2f} грн")

        elif choice == "0":
            for item in cart:
                products[item]["amount"] += 1

            cart.clear()
            print("До побачення! Неоплачені товари повернуто на склад.")
            return

        else:
            print("Неправильний вибір.")


def logged_as_user():
    while True:
        print("========КАТАЛОГ========")

        for product, info in products.items():
            print(f"{product}: {info['price']:.2f} грн")

        print("Бажаєте додати щось до кошика?")

        product_to_cart = input(
            "Введіть назву товару або 'вихід', щоб вийти: "
        )

        if product_to_cart in products:
            if products[product_to_cart]["amount"] > 0:
                cart.append(product_to_cart)
                products[product_to_cart]["amount"] -= 1
                print(f"{product_to_cart} додано до кошика.")
            else:
                print("Товар закінчився.")

        elif product_to_cart == "вихід":
            if cart:
                after_delete_menu()
            else:
                print("Ваш кошик порожній. До побачення!")

            return

        else:
            print("Товар не знайдено.")


def main():
    print("Ласкаво просимо до магазину!")

    account = int(
        input("Увійти як адміністратор — 1, як гість — 2: ")
    )

    if account == 1:
        password = input("Введіть пароль адміністратора: ")

        if password == admin_password:
            print("Вхід успішний. Ви увійшли як адміністратор.")
            print("========ЗАЛИШКИ ТОВАРІВ========")

            for product, info in products.items():
                print(f"{product}: {info['amount']} шт. залишилося")

        else:
            print("Неправильний пароль.")

    elif account == 2:
        logged_as_user()

    else:
        print("Неправильний варіант.")


if __name__ == "__main__":
    main()

    main()
