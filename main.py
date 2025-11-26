

from connection import *

user_name = "Groknut"
passwd = "qwerty"
d = "dev"

print(isUsernameTaken(user_name))
print(add_user(user_name, passwd, d))
print(isUsernameTaken(user_name))
uid = get_user(username = user_name)['user_id']
print(get_user(user_id = uid))
