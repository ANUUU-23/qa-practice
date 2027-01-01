from playwright.sync_api import Page, expect

def test_valid_login(page: Page):
    page.goto("https://www.saucedemo.com")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

def test_wrong_password(page: Page):
    page.goto("https://www.saucedemo.com")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("wrong")
    page.click("#login-button")
    expect(page.locator("[data-test='error']")).to_contain_text("do not match")

def test_locked_out_user(page: Page):
    page.goto("https://www.saucedemo.com")
    page.get_by_placeholder("Username").fill("locked_out_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.click("#login-button")
    expect(page.locator("[data-test='error']")).to_contain_text("locked out")

def test_empty_username(page: Page):
    page.goto("https://www.saucedemo.com")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.click("#login-button")
    expect(page.locator("[data-test='error']")).to_contain_text("Username is required")