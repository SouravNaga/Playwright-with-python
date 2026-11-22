import pytest

@pytest.mark.skip
def test_loginbyphone(setup):
    print("Login by phone")

@pytest.mark.skip
def test_loginbyfacebook(setup):
    print("Login by facebook")

def test_loginbyemail(setup):
    print("Login by email")

def test_signupbyphone():
    print("Sign up by phone")

def test_signupbyfacebook(setup):
    print("Sign up by facebook")

def test_signupbyemail(setup):
    print("Sign up by email")