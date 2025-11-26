

from config import database_path
from config import cursor, connect
import bcrypt
from datetime import datetime

def hash_passw(password: str) -> str:
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def verify_passwd(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def hash(data):
    sha256_hash = hashlib.new('sha256')
    sha256_hash.update(data.encode())
    return sha256_hash.hexdigest()

def check_login(username: str, password: str) -> int | None:
    user = cursor.execute("SELECT id, password FROM USERS WHERE username = ?", (username,)).fetchone()
    if user and verify_passwd(password, user['password']):
        return user['id']

def isUsernameTaken(username: str) -> bool:
    return cursor.execute(
            "SELECT id FROM USERS WHERE username = ?", (username, )
    ).fetchone() is None

def get_user(username: str = None, user_id: str = None) -> dict:

    if user_id is None and username is None:
        raise ValueError("user_id & username not found")
    if user_id is None:
        user_id = cursor.execute("SELECT id FROM USERS WHERE username = ?", (username,)).fetchone()[0]    
    if username is None:
        username = cursor.execute("SELECT username FROM USERS WHERE id = ?", (user_id,)).fetchone()[0]

    desc = cursor.execute("SELECT description FROM USERS WHERE id = ?", (user_id,)).fetchone()[0]
    theme = cursor.execute("SELECT theme FROM SETTINGS WHERE user_id = ?", (user_id, )).fetchone()[0]
    posts = cursor.execute("SELECT text, likes FROM POSTS WHERE user_id = ?", (user_id,)).fetchall()

    return {
        'user_id': user_id,
        'username': username,
        'description': desc,
        'theme': theme,
        'posts': posts
    }

def get_theme(user_id: int) -> str | None:
    return cursor.execute("SELECT theme FROM SETTINGS WHERE user_id = ?", (user_id, )).fetchone() is None

def update_theme(user_id: int, theme: str = "default") -> str:
    if get_theme(user_id):
        cursor.execute(r"""
            INSERT INTO SETTINGS (user_id) VALUES (?)
        """, (user_id,))
    else:
        cursor.execute(
            "UPDATE SETTINGS SET theme = ? WHERE user_id = ?", (theme, user_id)
        )
    connect.commit();
    return get_theme(user_id);

def add_user(username: str, password: str, description: str = "") -> int:
    cursor.execute(r"""
    INSERT INTO USERS (username, password, description) VALUES (?, ?, ?)
    """, (username, password, description))
    
    connect.commit()
    update_theme(get_user(username)['user_id']);
    return get_user(username)['user_id']
    
def add_post(user_id: int):
    cursor.execute(r"""
    INSERT INTO USERS (username, password, description) VALUES (?, ?, ?)
    """, (username, password, description))
        
    connect.commit()
