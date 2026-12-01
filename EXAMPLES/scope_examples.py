x = 42  # global variable


def function_a():
    y = 5  # local variable to function_a(), or nonlocal to function_b()
    __file__ = "wombats.txt"
    
    def function_b():
        z = 32  # local variable
        print("function_b(): z is", z)  # local scope
        print("function_b(): y is", y)  # nested (nonlocal) scope
        print("function_b(): x is", x)  # global scope
        print("function_b(): type(x) is", type(x))  # builtin scope
        print(f"{__file__ = }")  # builtin variable
        
    return function_b


f = function_a()  # calling function_a, which returns function_b
f()  # calling function_b
