import flet as ft 
from datetime import datetime

def main_page(page: ft.Page):
    page.title = 'Мое первое приложение!'
    page.theme_mode = ft.ThemeMode.LIGHT

    text_hello = ft.Text('Hello world')
    # text_hello = 'Hello world'

    greeting_history = []
    history_text = ft.Text(value='История приветствий:')

    def on_button_click(_):
        name = name_input.value
        
        if name:
            current_time = datetime.now().strftime("%Y,%m,%d - %H:%M:%S")
            text_hello.color = None
            text_hello.value = f'Hello {name}'
            name_input.value = None

            greeting_history.append(f"{name}({current_time})")
            print(greeting_history)

            history_text.value = "История приветствий:\n" + "\n".join(greeting_history)
        else:
            # name_input.label = 'Введите корректное имя!'
            text_hello.value = 'Введите корректное имя!'
            text_hello.color = ft.Colors.RED
            
            page.update()


    elevated_button = ft.ElevatedButton('send', icon=ft.Icons.SEND, 
                                        color=ft.Colors.GREEN, icon_color=ft.Colors.ORANGE, 
                                        on_click=on_button_click)

    elevated_button.icon = ft.Icons.ADD

    name_input = ft.TextField(label='Введите имя', on_submit=on_button_click, expand=True)


    def theme_change(_):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
        else:
            page.theme_mode = ft.ThemeMode.DARK


    theme_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_6, on_click=theme_change)

    def clear_history(_):
        greeting_history.clear()
        print(greeting_history)
        history_text.value = 'История приветствий: '

    clear_all_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=clear_history)
    
    def delete_last_item(_):
        if not greeting_history:
            text_hello.value = "История пуста!"
            text_hello.color = ft.Colors.RED
        else:
            greeting_history.pop()
            history_text.value = "История приветствий: \n"+"\n".join(greeting_history)
            text_hello.value = "Последний элемент удален"
            text_hello.color = ft.Colors.BLUE
        page.update()

    def sort_by_name(_):
        if greeting_history:
            greeting_history.sort()
            history_text.value = "История приветствий: \n" + "\n".join(greeting_history)
            text_hello.value = "Список отсортирован"
            text_hello.color = ft.Colors.AMBER
        page.update()

    btn_delete_last = ft.IconButton(icon=ft.Icons.BACKSPACE, on_click=delete_last_item, tooltip="Удалить последнее")
    btn_sort = ft.IconButton(icon=ft.Icons.SORT_BY_ALPHA, on_click=sort_by_name, tooltip="Сортировать")


    main_buttons = ft.Row([name_input, elevated_button, theme_button, clear_all_button,btn_delete_last,btn_sort])

    page.add(text_hello, main_buttons, history_text)


ft.run(main_page)