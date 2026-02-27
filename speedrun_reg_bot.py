import logging
from telegram.ext import Application, MessageHandler, filters, CommandHandler, ConversationHandler
from telegram import ReplyKeyboardMarkup, ReplyKeyboardRemove
import json


COLONIES = {}
USERS = []
BLOCKED_IPS = []

# Запускаем логгирование
logging.basicConfig(
 format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.DEBUG
)
logger = logging.getLogger(__name__)

with open("token.txt") as f:
    TOKEN = f.read().strip()


async def start(update, context):
    global user
    user = update.effective_user
    if user not in USERS:
        USERS.append(user)
    COLONIES.clear()
    reply_keyboard = [['/start', '/help']]
    if user['id'] in BLOCKED_IPS:
        reply_keyboard = [['/start']]
    markup = ReplyKeyboardMarkup(reply_keyboard, one_time_keyboard=False)
    await update.message.reply_text(
        f'Привет, {user['username']}. Этот бот предназначен для загрузки своих спидранов в таблицу лидеров сайта Speedrun.com. Ознакомься с возможностями бота с помощью команды "/help", после чего мы сможем начать.',
        reply_markup=markup
    )


async def help(update, context):
    reply_keyboard = [['/start', '/help']]
    markup = ReplyKeyboardMarkup(reply_keyboard, one_time_keyboard=False)
    await update.message.reply_text('Данный бот пока ничего не умеет)',
                                    reply_markup=markup
    )


def main():
    global application
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('help', help))
    application.run_polling()


if __name__ == '__main__':
    main()
