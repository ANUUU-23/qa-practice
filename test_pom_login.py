from playwright.sync_api import Page, expect
from login_page import LoginPage


def test_valid_login(page: Page):
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

def test_wrong_password(page: Page):
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "wrong")
    expect(login.error).to_contain_text("do not match")


def test_empty_username(page: Page):
    login = LoginPage(page)
    login.open()
    login.login("", "secret_sauce")
    expect(login.error).to_contain_text("Username is required")
