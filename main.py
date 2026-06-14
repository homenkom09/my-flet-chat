import flet as ft

# Инициализация профиля пользователя
from src.profile import init_profile

# Настройка верхней панели
from src.utils import setup_appbar

# Показ экрана авторизации
from src.auth import show_login_page


# Основная функция приложения
def main(page: ft.Page):

    # Подготавливаем элементы профиля
    init_profile(page)

    # Создаём верхнюю панель
    setup_appbar(page)

    # Заголовок окна
    page.title = "Authorization"

    # По умолчанию запускаем тёмную тему
    page.theme_mode = ft.ThemeMode.DARK

    # Выравнивание содержимого
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.MainAxisAlignment.CENTER

    # Показываем окно входа
    show_login_page(page)


# Запуск приложения
if __name__ == "__main__":
    ft.run(main)