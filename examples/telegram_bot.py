# Простой Telegram-бот: пересылает сообщения модели RiChat и возвращает ответ.
# pip install openai python-telegram-bot
# Переменные: RICHAT_API_KEY, TELEGRAM_TOKEN (токен от @BotFather)
import os
from openai import OpenAI
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

client = OpenAI(base_url="https://cabinet.richat.ru/api/v1", api_key=os.environ["RICHAT_API_KEY"])

async def reply(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    r = client.chat.completions.create(
        model="anthropic/claude-haiku-5.5",
        messages=[{"role": "system", "content": "Ты вежливый помощник."},
                  {"role": "user", "content": update.message.text}],
    )
    await update.message.reply_text(r.choices[0].message.content)

app = ApplicationBuilder().token(os.environ["TELEGRAM_TOKEN"]).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
app.run_polling()
