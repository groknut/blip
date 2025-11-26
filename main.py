

from connection import *

user_name = "Groknut"
passwd = "qwerty"
d = "dev"

print(new_user(user_name))
print(add_user(user_name, passwd, d))
print(new_user(user_name))
print(get_user(user_name))
