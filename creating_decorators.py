from datetime import datetime
from functools import wraps
import time
import random

def profile(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        return_value =  func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start} seconds")
    return wrapper


def show_called_time(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"{func.__name__} called at {datetime.now().ctime()}")
        return func(*args, **kwargs)

    return wrapper

@profile
@show_called_time
def spam():
    time.sleep(random.randint(1, 3))
    print("Hello from spam()")

# spam = toast(spam)

@show_called_time
def ham(name):
    print(f"Hello, {name}")

spam()
ham("Bill")
spam()
ham("Ted")
print(spam, ham)
spam()

spam()
spam()
spam()
spam()
spam()