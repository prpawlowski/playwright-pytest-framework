from pages.login_page import LoginPage

def test_successful_login(page):
    login = LoginPage(page)
    login.open()
    login.login("demo", "demo123")
    assert "dashboard" in page.url.lower()

def test_invalid_login_shows_error(page):
    login = LoginPage(page)
    login.open()
    login.login("bad", "bad")
    assert login.error_text()