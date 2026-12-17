def replace_empty(func):
    def wrapper(text):
        result = func(text)
        if result == "":
            return "Пусто"
        return result
    return wrapper