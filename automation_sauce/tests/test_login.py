from itertools import product

import pytest
from playwright.sync_api import Page , expect

from automation_sauce.src.pages.LoginPage import LoginPage

@pytest.mark.parametrize(
    "credentials2",
    [
        {"username": "standard_user", "password": "secret_sauce"},
        {"username": "problem_user", "password": "secret_sauce"},
        {"username": "performance_glitch_user", "password": "secret_sauce"},
        {"username": "error_user", "password": "secret_sauce"},
        {"username": "visual_user", "password": "secret_sauce"},
    ]
)

def test_valid_login(set_up_tear_down, credentials2) ->None:
    page = set_up_tear_down
    # credentials = {
    #     "username": "standard_user",
    #     "password": "secret_sauce"
    # }
    login_p = LoginPage(page)
    login_p.do_login(credentials2)
    assert page.url == "https://www.saucedemo.com/inventory.html"

@pytest.mark.parametrize(
    "credentials1",
    [
        {"username": "stand_sauce", "password": "secre_sauce"},
        {"username": "wrong_user", "password": "secret_sauce"},
        {"username": "standard_user", "password": "wrong_pass"},
        {"username": "a s d f ", "password": "secr et_s auce"},
        {"username": "测试用户", "password": "测试密码"},
        {"username":"!@#$#$43","password":"123343f"}
    ]
)

def test_invalid_username_and_password_login(set_up_tear_down,credentials1) ->None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    product_p = login_p.do_login(credentials1)
    error_msg = "Username and password do not match any user in this service"
    expect(login_p.err_msg_loc).to_contain_text(error_msg)

def test_empty_username_correct_password(set_up_tear_down) ->None:
    page = set_up_tear_down
    credentials = {
        "username": "",
        "password": "secret_sauce"
    }
    login_p = LoginPage(page)
    product_p = login_p.do_login(credentials)
    error_msg = "Username is required"
    expect(login_p.err_msg_loc).to_contain_text(error_msg)

def test_empty_username_empty_password(set_up_tear_down) ->None:
    page = set_up_tear_down
    credentials = {
        "username": "",
        "password": ""
    }
    login_p = LoginPage(page)
    product_p = login_p.do_login(credentials)
    assert page.url == "https://www.saucedemo.com/"

def test_username_and_empty_password_login(set_up_tear_down) -> None:
    page = set_up_tear_down
    credentials = {
        "username": "standard_user",
        "password": ""
    }
    login_p = LoginPage(page)
    login_p.do_login(credentials)

    error_msg = "Password is required"
    expect(login_p.err_msg_loc).to_contain_text(error_msg)

def test_locked_out_login(set_up_tear_down) -> None:
    page = set_up_tear_down
    credentials = {
        "username": "locked_out_user",
        "password": "secret_sauce"
    }
    login_p = LoginPage(page)
    login_p.do_login(credentials)
    error_msg = "Sorry, this user has been locked out"
    expect(login_p.err_msg_loc).to_contain_text(error_msg)







