

## Blip - experimental engine for Twitter-Like Clone

### Структура базы данных
**USERS**
```sql
id INTEGER PRIMARY KEY NOT NULL UNIQUE,
username TEXT NOT NULL,
password TEXT NOT NULL,
description TEXT NOT NULL
```
**POSTS**
```sql
id INTEGER PRIMARY KEY NOT NULL UNIQUE,
user_id INTEGER NOT NULL,
text TEXT NOT NULL,
FOREIGN KEY ('user_id') REFERENCES `USERS`(`id`)
```
**SETTINGS**
```sql
id INTEGER PRIMARY KEY NOT NULL UNiQUE,
user_id INTEGER NOT NULL UNIQUE,
theme TEXT NOT NULL DEFAULT 'default'
```

### Сценарии (клиент)
1. Регистрация/авторизация -> username/password
2. Профиль пользователя -> отображение username, посты аккаунта, описание профиля
3. Лента постов -> автор поста, текст
4. Настройки -> удалить аккаунт, сменить username, возможность поменять тему сайта

### Сценарии (сервер)
1. Регистрация пользователя -> если юзер занят, то кидаем output, иначе создаем аккаунт
2. Авторизация пользователя -> проверяем существование такого пользователя, если есть, то заходим в сессию
3. Когда открываем профиль -> получаем данные об аккаунте
4. Когда переходим в ленту -> загружаем все посты
5. В настройках -> можно сменить пароль/username (требуется подтверждение по паролю текущему), можно удалить аккаунт (очистить все записи), поменять тему сайта (radio кнопки с label, в которых находится превью темы)
6. Если будет ошибка -> вывести в output


### План
1. Реализация сценариев
2. Реализация приложения
3. Реализация конфигурации
4. Настройка тем
5. Реализация api
6. Реализация тем
