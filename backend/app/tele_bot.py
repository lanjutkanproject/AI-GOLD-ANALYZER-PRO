# Telegram bot runner (simple webhook/polling)
import os
from telegram import Bot, Update
from telegram.ext import Updater, CommandHandler, CallbackContext
import requests

TELEGRAM_TOKEN = os.getenv('TELEGRAM_TOKEN')
BACKEND = os.getenv('BACKEND_HOST', 'http://backend:8000')

if not TELEGRAM_TOKEN:
    print('No TELEGRAM_TOKEN provided, telegram bot will not start')
else:
    bot = Bot(token=TELEGRAM_TOKEN)
    updater = Updater(token=TELEGRAM_TOKEN, use_context=True)
    dispatcher = updater.dispatcher

    def start(update: Update, context: CallbackContext):
        update.message.reply_text('AI GOLD ANALYZER Bot online')

    def status(update: Update, context: CallbackContext):
        try:
            r = requests.get(f"{BACKEND}/dashboard")
            update.message.reply_text(str(r.json()))
        except Exception as e:
            update.message.reply_text('Error: ' + str(e))

    dispatcher.add_handler(CommandHandler('start', start))
    dispatcher.add_handler(CommandHandler('status', status))

    if __name__ == '__main__':
        updater.start_polling()
        print('Telegram bot started')
        updater.idle()
