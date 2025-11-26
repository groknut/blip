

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
likes INTEGER NOT NULL,
FOREIGN KEY ('user_id') REFERENCES `USERS`(`id`)
```
**SETTINGS**
```sql
id INTEGER PRIMARY KEY NOT NULL UNiQUE,
user_id INTEGER NOT NULL UNIQUE,
theme TEXT NOT NULL DEFAULT 'default'
```

### Дизайн
Обсуждается.

Дизайн: 4 кнопки слева сбоку (Профиль, Лента, Настройки, О проекте) и лента справа

посты состоят из текста.  К посту прилагается кнопка реакции

### Роадмап

1. Обсуждение дизайна (4 кнопки слева сбоку) и лента справа
2. Работа с output для уведомлений об ошибке/успшеной регистрации
3. Реализация приложения на display grid
4. Подготовить несколько тем
5. Дописать функции для БД
6. Реализовать написание постов

