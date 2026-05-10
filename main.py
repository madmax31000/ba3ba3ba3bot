import os
import asyncio
import aiohttp
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

users = set()

@dp.message(Command("start"))
async def start(message: types.Message):
    users.add(message.chat.id)
    await message.answer("Bot activé. Vous recevrez une alerte quand le quota sera disponible.")

async def check_site():
    while True:
        try:
            # ICI tu mettras plus tard le vrai lien/API à surveiller
            quota_disponible = False

            if quota_disponible:
                for user_id in users:
                    await bot.send_message(user_id, "🚨 Quota disponible ! Inscrivez-vous maintenant.")
        except Exception as e:
            print("Erreur :", e)

        await asyncio.sleep(30)

async def main():
    asyncio.create_task(check_site())
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())