print("hello")

# decorator function
def logger(func):
    def wrapper(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        result = func(*args, **kwargs)
        print("function finished")
        return result
    return wrapper

@ logger
def add(a,b):
    return a + b

answer = add(3343,34)
print(answer)
