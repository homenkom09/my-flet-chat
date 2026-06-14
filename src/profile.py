import flet as ft
import src.models as models
from src.chat import open_chat

_add_form = None
_add_user_button_click = None

def init_profile(page: ft.Page):
    global _add_form, _add_user_button_click
    name_field = ft.TextField(label="Имя", hint_text="Введите имя")
    surname_field = ft.TextField(label="Фамилия", hint_text="Введите фамилию")
    save_btn = ft.Button("Сохранить")
    cancel_btn = ft.Button("Отменить")

    _add_form = ft.Column(
        controls=[name_field, surname_field, ft.Row([save_btn, cancel_btn], alignment=ft.MainAxisAlignment.CENTER)],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        visible=False
    )

    def save_user(e):
        name = name_field.value.strip()
        surname = surname_field.value.strip()
        if name and surname:
            models.chats_list.append({"name": name, "surname": surname, "is_favorite": False, "messages": []})
            update_chats_listview(page)
            _add_form.visible = False
            name_field.value = ""
            surname_field.value = ""
            page.update()

    def cancel_add(e):
        _add_form.visible = False
        name_field.value = ""
        surname_field.value = ""
        page.update()

    def on_add_click(e):
        _add_form.visible = True
        name_field.value = ""
        surname_field.value = ""
        page.update()

    save_btn.on_click = save_user
    cancel_btn.on_click = cancel_add
    _add_user_button_click = on_add_click

def rebuild_ui(page: ft.Page, right_column_content):
    initials = current_user_name[0].upper() + current_user_surname[0].upper()
    if not hasattr(rebuild_ui, "chats_listview"):
        rebuild_ui.chats_listview = ft.ListView(spacing=5, height=200)
    update_chats_listview(page)
    left_column = ft.Column(
        alignment=ft.MainAxisAlignment.START,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.CircleAvatar(
                content=ft.Text(initials, size=30),
                bgcolor=ft.Colors.PRIMARY,
                color=ft.Colors.ON_PRIMARY,
                radius=40,
            ),
            ft.Text(f"{current_user_name} {current_user_surname}", size=20, weight=ft.FontWeight.W_500),
            ft.Divider(height=20),
            ft.Text("Список чатов", size=16, weight=ft.FontWeight.W_600),
            ft.IconButton(
                icon=ft.Icons.ADD,
                icon_size=30,
                tooltip="Добавить собеседника",
                on_click=_add_user_button_click,
            ),
            _add_form,
            rebuild_ui.chats_listview,
        ],
    )
    page.clean()
    page.add(
        ft.Row(
            controls=[
                ft.Container(content=left_column, expand=True, alignment=ft.Alignment(0, 0)),
                ft.VerticalDivider(),
                ft.Container(content=right_column_content, expand=True, alignment=ft.Alignment(0, 0)),
            ],
            expand=True,
        )
    )
    page.update()

def update_chats_listview(page: ft.Page):
    if not hasattr(rebuild_ui, "chats_listview"):
        return
    lv = rebuild_ui.chats_listview
    lv.controls.clear()
    for idx, chat in enumerate(models.chats_list):
        if chat.get('is_favorite', False):
            lv.controls.append(
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.STAR),
                    title=ft.Text("Избранное"),
                    on_click=lambda e, idx=idx: open_chat(page, idx),
                )
            )
        else:
            lv.controls.append(
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.CHAT),
                    title=ft.Text(f"{chat['name']} {chat['surname']}"),
                    on_click=lambda e, idx=idx: open_chat(page, idx),
                )
            )
    page.update()

def show_profile(page: ft.Page, name: str, surname: str):
    global current_user_name, current_user_surname, current_open_chat_index
    current_user_name = name
    current_user_surname = surname
    current_open_chat_index = None
    if not any(chat.get('is_favorite', False) for chat in models.chats_list):
        models.chats_list.append({"is_favorite": True, "messages": []})
        update_chats_listview(page)
    right_welcome = ft.Column(
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[ft.Text("Добро пожаловать!", size=24)]
    )
    rebuild_ui(page, right_welcome)