import flet as ft
from src.profile import show_profile, update_chats_listview

def show_login_page(page: ft.Page):
    password_field = ft.TextField(
        label="Password",
        password=True,
        can_reveal_password=True,
        hint_text="Enter password"
    )

    def on_login(e):
        if password_field.value == "123qwe":
            page.clean()
            first_name_field = ft.TextField(label="Name", hint_text="Enter a name")
            last_name_field = ft.TextField(label="Last name", hint_text="Enter your last name")

            def on_name_submit(e):
                if first_name_field.value.strip() and last_name_field.value.strip():
                    name = first_name_field.value.strip()
                    surname = last_name_field.value.strip()
                    update_chats_listview(page)
                    show_profile(page, name, surname)

            submit_btn = ft.Button(content="Next", on_click=on_name_submit)
            page.add(
                ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[first_name_field, last_name_field, submit_btn],
                )
            )
            page.update()

    page.add(
        ft.SafeArea(
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text("Welcome!", size=24, weight=ft.FontWeight.W_600),
                    password_field,
                    ft.Button(content="Login", on_click=on_login)
                ]
            )
        )
    )
    page.update()