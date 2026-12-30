import pytest

'''
Approach -1 
@pytest_practice.mark.order(1)
def test_loginbyphone(setup):
    print("Login by phone")

@pytest_practice.mark.order(6)
def test_loginbyfacebook(setup):
    print("Login by facebook")
@pytest_practice.mark.order(5)
def test_loginbyemail(setup):
    print("Login by email")
@pytest_practice.mark.order(4)
def test_signupbyphone():
    print("Sign up by phone")
@pytest_practice.mark.order(3)
def test_signupbyfacebook(setup):
    print("Sign up by facebook")
@pytest_practice.mark.order(2)
def test_signupbyemail(setup):
    print("Sign up by email")
'''
@pytest.mark.order(1)
def test_signupbyphone():
    print("Sign up by phone")
@pytest.mark.order(before = "test_signupbyemail")
def test_signupbyfacebook():
    print("Sign up by facebook")
@pytest.mark.order(after = "test_signupbyfacebook")
def test_signupbyemail():
    print("Sign up by email")
