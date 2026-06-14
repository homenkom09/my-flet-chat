import flet as ft

# Все функции, связанные с оформлением приложения.
# При смене темы значения пересчитываются автоматически.


def get_message_bgcolor(page):
    # Цвет фона сообщений зависит от темы приложения
    if page.theme_mode == ft.ThemeMode.LIGHT:
        return ft.Colors.GREY_200

    return ft.Colors.GREY_800


def get_text_color(page):
    # Для читаемости меняем цвет текста
    if page.theme_mode == ft.ThemeMode.LIGHT:
        return ft.Colors.BLACK

    return ft.Colors.WHITE