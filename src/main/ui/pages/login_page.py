from playwright.sync_api import  Page

class LoginPage:
    # Создаем класс для страницы авторизации
    URL = "https://www.saucedemo.com/"
    # Констурктор вызывается при создании объекта
    def __init__(self, page: Page):
        self.page = page
        self.enter_username = page.get_by_role("textbox", name="username")
        self.enter_password = page.get_by_role("textbox", name="password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error_message = page.locator("h3[data-test='error']")

    # Метод для перехода на страницу
    def open(self):
        self.page.goto(self.URL)

    # Метод для авторизации
    def login(self, username: str, password: str):
        self.enter_username.fill(username)
        self.enter_password.fill(password)
        self.login_button.click()

    # Метод возвращающий текст ошибки
    def get_error_message(self) -> str:
        return self.error_message.inner_text()

