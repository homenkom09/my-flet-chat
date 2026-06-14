import flet as ft

# Общие данные приложения
import src.models as models

# Цвета интерфейса
from src.styles import (
    get_message_bgcolor,
    get_text_color,
)


# Создание одного сообщения
def create_message(text, page):

    return ft.Container(

        content=ft.Text(
            text,

            # Цвет текста зависит от темы
            color=get_text_color(page),
        ),

        padding=10,

        border_radius=8,

        # Цвет фона зависит от темы
        bgcolor=get_message_bgcolor(page),
    )


# Открытие выбранного чата
def open_chat(page, chat_index):

    # Импорт внутри функции
    # чтобы не получить циклический импорт
    from src.profile import rebuild_ui

    models.current_open_chat_index = chat_index

    chat = models.chats_list[chat_index]

    if "messages" not in chat:
        chat["messages"] = []

    # Область сообщений
    messages_view = ft.ListView(
        expand=True,
        spacing=10,
        auto_scroll=True,
    )

    # Перерисовка всех сообщений
    def redraw_messages():

        messages_view.controls.clear()

        for msg in chat["messages"]:

            messages_view.controls.append(
                create_message(
                    msg["text"],
                    page,
                )
            )

    redraw_messages()

    # Поле ввода
    message_field = ft.TextField(
        label="Сообщение",
        multiline=True,
        min_lines=1,
        max_lines=5,
        expand=True
    )

    # Отправка сообщения
    def send_message(e):

        text = message_field.value.strip()

        if not text:
            return

        # Сохраняем сообщение
        chat["messages"].append({
            "text": text
        })

        # Обновляем отображение
        redraw_messages()

        message_field.value = ""

        page.update()

    send_button = ft.IconButton(
        icon=ft.Icons.SEND,
        on_click=send_message,
    )

    input_row = ft.Row(
        controls=[
            message_field,
            send_button,
        ]
    )

    right_content = ft.Column(

        controls=[

            ft.Container(
                content=messages_view,
                expand=True,
                padding=10,
            ),

            ft.Divider(),

            ft.Container(
                content=input_row,
                padding=10,
            ),
        ],

        expand=True,
    )

    rebuild_ui(
        page,
        right_content,
    )