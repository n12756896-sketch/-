from decorators import replace_empty


@replace_empty
def get_text(text):
    return text.strip()


print(get_text("Привіт"))  # Привіт
print(get_text(""))        # Пусто