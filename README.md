# RiChat

Конструктор ИИ-ассистентов и API к 300+ нейросетям через один ключ.

[Сайт](https://richat.ru) · [API и получение ключа](https://richat.ru/api)

## Быстрый старт

API совместим с OpenAI. Базовый адрес: `https://cabinet.richat.ru/api/v1`. Ключ берётся на [richat.ru/api](https://richat.ru/api).

```bash
export RICHAT_API_KEY=ваш_ключ
curl https://cabinet.richat.ru/api/v1/chat/completions \
  -H "Authorization: Bearer $RICHAT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "anthropic/claude-haiku-5.5", "messages": [{"role": "user", "content": "Привет"}]}'
```

## Примеры
- [examples/python_openai_sdk.py](examples/python_openai_sdk.py): запрос через официальную библиотеку OpenAI
- [examples/stream.py](examples/stream.py): потоковый ответ
- [examples/node.mjs](examples/node.mjs): Node.js без зависимостей
- [examples/telegram_bot.py](examples/telegram_bot.py): простой Telegram-бот

Модель задаётся именем в запросе: меняйте строку `model`, остальной код не меняется. Список моделей смотрите в кабинете на richat.ru.

## Другие проекты
- [richat-mailer](https://github.com/richat-ru/richat-mailer): агент рассылок

Примеры предоставлены как есть и не проверялись на всех моделях.
