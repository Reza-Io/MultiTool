import os                                                   # قرار دادن اسم در سلام و بای

def get_name():
    folder = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(folder, "Settings Hello And Bye.txt")
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return ""

def save_name(name):
    folder = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(folder, "Settings Hello And Bye.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(name)

#------------------------------------------------------------

import os                                                   # تعویض رمز عبور

def get_password():
    folder = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(folder, "Settings Password.txt")
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        return ""

def save_password(password):
    folder = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(folder, "Settings Password.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(password)

#------------------------------------------------------------
