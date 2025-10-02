'''def uppercase_result(old_func):
    def new_func(*args, **kwargs):
        res = old_func(*args, **kwargs)
        if isinstance(res, str):
            return res.upper()
        return res
    return new_func

@uppercase_result
def get_masseg():
    return "Привет мир!"
get_masseg()'''




def log_function_call(old_func):
    def new_func(*args):
        print(f'{old_func.__name__}: {args}')
        return old_func(*args)
    return new_func

@log_function_call
def add(a,b):
    return a + b
add(5, 3)


