# Bootstrap Web Homework

Домашняя работа по созданию простого веб-приложения без фреймворков.

## Что реализовано

- HTML-страницы на Bootstrap:
  - Главная
  - Каталог
  - Категория
  - Контакты
- Подключение Bootstrap через удаленный CDN.
- Простое веб-приложение на Python.
- На любой GET-запрос сервер возвращает страницу `contacts.html`.
- HTML-файл читается через контекстный менеджер `with open()`.
- Content-Type ответа: `text/html; charset=utf-8`.
- Сервер принимает POST-запрос из формы контактов.
- Полученные POST-данные выводятся в консоль.

## Структура проекта

```text
bootstrap_web_homework/
├── index.html
├── catalog.html
├── category.html
├── contacts.html
├── server.py
├── README.md
└── .gitignore
