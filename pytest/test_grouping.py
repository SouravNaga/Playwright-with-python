import pytest

@pytest.mark.regression
@pytest.mark.sanity
def test_loginbyphone(setup):
    print("Login by phone")

@pytest.mark.sanity
def test_loginbyfacebook(setup):
    print("Login by facebook")
@pytest.mark.sanity
def test_loginbyemail(setup):
    print("Login by email")
@pytest.mark.sanity
def test_signupbyphone():
    print("Sign up by phone")
@pytest.mark.regression
def test_signupbyfacebook(setup):
    print("Sign up by facebook")
@pytest.mark.sanity
def test_signupbyemail(setup):
    print("Sign up by email")