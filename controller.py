import time

import main
import views
import SCYFR


def handle_make_pizza():
    succes, msg = main.start_pizza()
    if not succes:
        views.show_error(msg)
        return
    views.show_message(msg)
    chosen_toppings = views.ask_topping(main.Avalable_toppings)

    for topping in chosen_toppings:
        if topping:
            ok, top_msg = main.add_topping(topping)
            if ok:
                views.show_message(top_msg)
            else:
                views.show_error(top_msg)

    views.show_message('Отправляем пиццу в печь...')
    baked, res = main.bake_pizza()
    if baked:
        views.show_finished_pizza(res)
    else:
        views.show_error(res)


def handle_show_status():
    current_state = main.get_status()
    views.show_status(current_state)


def handle_restock():
    password = views.ask_password()
    if SCYFR.check_admin_password(password):
        msg = main.restock_ingredients()
        views.show_message(msg)
    else:
        views.show_error('Неверный пароль! Доступ к пополнению запасов запрещён.')

def menu_two():
    total = 0
    views.show_seconds_menu()
    a = views.ask_sec_menu_choice()
    if a == 2:
        handle_make_pizza()
    elif a == 1:
        print("Меню")
        views.show_pizza_menu()
        b = views.ask_pizza_choice()
        total = total + main.Pizza[b]
        print(f"Цена вашего заказа: {total} руб.")
        views.show_message('Разогрев печи...')
        time.sleep(2)
        views.show_message('Отправляем пиццу в печь...')
        time.sleep(2)
        views.show_message('Готовится...')
        time.sleep(2)
        views.show_message('Готово')
    else:
        print("Неизвестная команда")

def run_robot():
    while True:
        choice = views.ask_menu_choice()
        if choice == '1':
            menu_two()
        elif choice == '2':
            handle_show_status()
        elif choice == '3':
            handle_restock()
        elif choice == '0':
            views.show_message('Выключение системы...')
            break
        else:
            views.show_error('Неизвестная команда')
        views.show_menu()
