import os
import pickle

password = "admin123"  # hardcoded password
SECRET_KEY = "sk-12345"  # exposed API key

def get_user_data(user_input):
    query = "SELECT * FROM users WHERE id = " + user_input  # SQL injection
    result = eval(user_input)  # dangerous eval
    return result

def divide(a, b):
    return a / b  # no zero check
