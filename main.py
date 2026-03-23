import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('BOT_TOKEN')

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_command(message: Message):
    await message.answer("hello i'm your first BOT")


@dp.message(Command(commands='help'))
async def help_command(message: Message):
    await message.reply("I'm here to help you")


@dp.message(Command(commands='info'))
async def info_command(message: Message):
    await message.answer("/start - to start the bot\n/help - to get help")


@dp.message(F.text)
async def message_handler (message: Message):
    await message.reply(f'your text is {message.text}')


@dp.message(F.photo)
async def photo_handler (message: Message):
    await message.reply(f'Nice photo')

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())