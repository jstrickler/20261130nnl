"""
    Generic decorator implementations.

    |---|--------------|-----------|---------------|
    | # |implemented as| modifies  |has parameters |
    |---|--------------|-----------|---------------|
    | 1 |function      | function  | NO            |
    | 2 |function      | function  | YES           |
    | 3 |function      | class     | NO            |
    | 4 |function      | class     | YES           |
    | 5 |class         | function  | NO            |
    | 6 |class         | function  | YES           |
    | 7 |class         | class     | NO            |
    | 8 |class         | class     | YES           |
    |---|--------------|-----------|---------------|
"""
from functools import wraps

#===============================================================
# 1.
#===============================================================
def DECORATOR(original_function):
    """
    function decorator implemented as function, with no parameters

    decorator returns wrapper (replacement function)
    """

    @wraps(original_function)
    def WRAPPER(*args, **kwargs): # replaces original function
        # extra code
        return_value = original_function(*args, **kwargs)
        # extra code
        return return_value
    
    return WRAPPER

# USAGE:
#  @DECORATOR
#  def FUNCTION():
#      pass
# 
#  same as
#  FUNCTION = DECORATOR(FUNCTION)

#===============================================================
# 2.
#===============================================================
def DECORATOR(*args, **kwargs):
    """
    function decorator implemented as function, with parameters

    decorator accepts params, returns wrapper factory
    wrapper factory returns wrapper (replacement function)
    """
    def WRAPPER_FACTORY(original_function):
        @wraps(original_function)

        def WRAPPER(*args, **kwargs): # replaces target of decorator
            # extra code
            return_value = original_function(*args, **kwargs)
            # extra code
            return return_value
        
        return WRAPPER
    return WRAPPER_FACTORY

# USAGE:
# @DECORATOR(args)
# def FUNCTION():
#     pass
# 
# same as
# FUNCTION = DECORATOR(args)(FUNCTION)

#===============================================================
# 3.
#===============================================================
def DECORATOR(original_class):
    """
    class decorator implemented as function, with no parameters

    decorator function modifies and returns original class, or provides alternate replacement
    """
    # modify original_class...
    return original_class

# USAGE:
# @DECORATOR
# class CLASS:
#     pass
#
# same as
# CLASS = DECORATOR(CLASS)

#===============================================================
# 4. 
#===============================================================
def DECORATOR(*args, **kwargs):
    """
    class decorator implemented as function, with parameters

    decorator accepts argument, returns class modifier

    class modifier accepts original class, modifies class, returns class
    """
    def CLASS_MODIFIER(original_class):
        # modify original_class using args/kwargs...
        return original_class
    return CLASS_MODIFIER

# @DECORATOR(args)
# class CLASS:
#     pass
#
# same as
# CLASS = DECORATOR(args)(CLASS)

#===============================================================
# 5.
#===============================================================
class DECORATOR:
    """
    function decorator implemented as class, with no parameters

    __init__() accepts original function
    __call__() is wrapper (replacement function)
    """
    def __init__(self, original_function):
        self._original_function = original_function

    def __call__(self, *args, **kwargs):  # replacement function
        # extra code
        return_value = self._original_function(*args, **kwargs)
        # extra code
        return return_value

# @DECORATOR
# def FUNCTION():
#    pass
#
# same as
# FUNCTION = DECORATOR(FUNCTION)

#===============================================================
# 6.
#===============================================================

class DECORATOR:
    """
    function decorator implemented as class, with parameters

    __init__() accepts parameters, stores in 'self'
    __call__() accepts original function, returns wrapper (replacement function)
    """
    def __init__(self, *deco_args, **deco_kwargs):
        self._deco_args = deco_args
        self._deco_kwargs = deco_kwargs

    def __call__(self, original_function):   # wrapper factory
        def WRAPPER(*func_args, **func_kwargs):
            # extra code using self._deco_args and self._deco_kwargs as needed
            return_value = original_function(*func_args, **func_kwargs)
            # extra code using self._*args
            return return_value
        return WRAPPER

# @DECORATOR(params)
# def FUNCTION():
#    pass
#
# same as
# FUNCTION = DECORATOR(params)(FUNCTION)

#===============================================================
# 7.
#===============================================================
class DECORATOR:
    """
    class decorator implemented as class, with no parameters

    __init__() accepts original class
    __call__() modifies original class, returns original class (or replacement)
    """
    def __init__(self, original_class):
        self._original_class = original_class

    def __call__(self):
        # modify self._original_class
        return self._original_class # or replacement
    
# @DECORATOR
# class CLASS:
#     pass
#
# same as
# CLASS = DECORATOR(CLASS)

#===============================================================
# 8.
#===============================================================    
class DECORATOR:
    """
    class decorator implemented as class, with parameters

    __init__() accepts decorator parameters
    
    __call__() accepts original class, returns wrapper
    
    wrapper modifies original class, returns original class (or replacement)
    """
    def __init__(self, *deco_args, **deco_kwargs):
        self._deco_args = deco_args
        self._deco_kwargs = deco_kwargs

    def __call__(self, original_class):
        # modify self._original_class
        return original_class # or replacement
    
# @DECORATOR(params)
# class CLASS:
#     pass
#
# same as
# CLASS = DECORATOR(params)(CLASS)
