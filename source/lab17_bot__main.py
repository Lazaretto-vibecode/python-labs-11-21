import asyncio
import os
from aiogram import Bot, Dispatcher, Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

router = Router()
tasks: dict[int, list[str]] = {}
keyboard = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Список")]], resize_keyboard=True)

@router.message(CommandStart())
async def start(message: Message):
    await message.answer("Привет! Добавь задачу командой /add текст, посмотреть — /list, удалить — /delete номер.", reply_markup=keyboard)

@router.message(Command("add"))
async def add(message: Message):
    title = (message.text or "").partition(" ")[2].strip()
    if not title:
        await message.answer("Укажи название после /add")
        return
    tasks.setdefault(message.from_user.id, []).append(title)
    await message.answer("Задача добавлена")

@router.message(Command("list"))
@router.message(F.text == "Список")
async def show(message: Message):
    items = tasks.get(message.from_user.id, [])
    await message.answer("\n".join(f"{i}. {item}" for i, item in enumerate(items, 1)) or "Задач пока нет")

@router.message(Command("delete"))
async def delete(message: Message):
    value = (message.text or "").partition(" ")[2].strip()
    items = tasks.get(message.from_user.id, [])
    if not value.isdigit() or not 1 <= int(value) <= len(items):
        await message.answer("Укажи существующий номер задачи")
        return
    items.pop(int(value) - 1)
    await message.answer("Задача удалена")

async def main():
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise SystemExit("Укажите BOT_TOKEN в переменных окружения")
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(Bot(token=token))

if __name__ == "__main__":
    asyncio.run(main())
