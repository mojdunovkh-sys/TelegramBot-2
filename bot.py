import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command
from datetime import datetime
import aioschedule

TOKEN = "8461573571:AAFVlIzLrz6Gb3qrscwdNm9yjvdstY-oxYA"  
VACATION_DATE = datetime(2026, 2, 1, 9, 0)  
CHANNEL_ID = "@TyalandBot"  # или chat_id для приватного канала

bot = Bot(token=TOKEN)
dp = Dispatcher()


def days_until_vacation():
    today = datetime.now().date()
    delta = (VACATION_DATE.date() - today).days
    return delta if delta > 0 else 0


def days_hours_until_vacation():
    now = datetime.now()
    delta = VACATION_DATE - now
    days = delta.days
    hours = delta.seconds // 3600
    if days < 0:
        return 0, 0
    return days, hours


# ---------- ХЭНДЛЕРЫ ----------
@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(
        "👋 Привет!\n"
        "Я помогу отслеживать сколько осталось до отпуска 🌴\n\n"
        "Доступные команды:\n"
        "• /Days — узнать сколько дней и часов осталось до отпуска"
    )


@dp.message(Command("Days"))
async def personal_countdown(message: Message):
    days, hours = days_hours_until_vacation()
    await message.answer(f"⏳ До отпуска осталось {days} дней и {hours} часов!")


# ---------- ОТПРАВКА В КАНАЛ ----------
async def send_vacation_countdown():
    days_left = days_until_vacation()
    text = f"🌴 До отпуска осталось {days_left} дней!"
    await bot.send_message(CHANNEL_ID, text)


# ---------- ПЛАНИРОВЩИК ----------
async def scheduler():
    aioschedule.every().monday.at("13:00").do(send_vacation_countdown)
    while True:
        await aioschedule.run_pending()
        await asyncio.sleep(1)


async def main():
    print("✅ Бот запущен и слушает команды...")
    asyncio.create_task(scheduler())
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
