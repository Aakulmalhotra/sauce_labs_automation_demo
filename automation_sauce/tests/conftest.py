import pytest

@pytest.fixture()
def set_up_tear_down(page):
    page.set_viewport_size({'width': 1280, 'height': 720})
    page.goto("https://www.saucedemo.com/")
    return page
