import flet as ft

# Общие данные приложения
import src.models as models

# Открытие чата
from src.chat import open_chat


# Создание переключателя темы
def create_theme_switch(page):

    def handle_switch_change(e):

        # Меняем тему
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
            switch.thumb_icon = ft.Icons.LIGHT_MODE

        else:
            page.theme_mode = ft.ThemeMode.DARK
            switch.thumb_icon = ft.Icons.DARK_MODE

        page.update()

        # Если открыт чат —
        # обновляем его оформление
        if models.current_open_chat_index is not None:
            open_chat(
                page,
                models.current_open_chat_index,
            )

    switch = ft.Switch(
        thumb_icon=ft.Icons.DARK_MODE,
        on_change=handle_switch_change,
    )

    return switch


# Создание верхней панели
def setup_appbar(page):

    page.appbar = ft.AppBar(
        leading_width=40,

        title=ft.Text(
            "This is my app"
        ),

        center_title=False,

        bgcolor=ft.Colors.SURFACE_CONTAINER,

        actions=[
            ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[
                    create_theme_switch(page)
                ]
            )
        ],
    )