import pytest

@pytest.mark.parametrize("username,password,expected", [
    ("admin", "1234", True),
    ("admin", "wrong", False),
    ("wrong", "1234", False),
    ("", "1234", False),
    ("admin", "", False),
])
@pytest.mark.skip(reason="Not ready yet")
def test_login(username, password, expected):
    print("test_login", username, password)


@pytest.mark.parametrize("text", [
    ("sourav"),
("babai"),
("arnab"),
("choto")])

@pytest.mark.skip(reason="Not ready yet")
def test_login(text, expected):
    print("test_login", text)


@pytest.mark.parametrize("url,expected_title", [
    ("https://www.google.com",    "Google"),
    ("https://www.wikipedia.org", "Wikipedia"),
    ("https://www.python.org",    "Python"),
    ("https://playwright.dev",    "Playwright"),
])
def test_site_title(page, url, expected_title):
    page.goto(url)
    assert expected_title in page.title(), \
        f"{url} এর title-এ '{expected_title}'"