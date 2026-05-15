import asyncio
import logging
from aiogram import Bot, Dispatcher

from config.malumot import BOT_TOKEN, ADMINS
from db.database import init_db

from handler.start import start_router
from handler.savol import savol_router
from handler.payment import payment_router
from handler.admin import admin_router
from handler.nurture import nurture_xabar_yuborish

logging.basicConfig(level=logging.INFO)

dp = Dispatcher()
bot = Bot(token=BOT_TOKEN)


async def main():
    init_db()

    # Adminlarga xabar
    for admin_id in ADMINS:
        try:
            await bot.send_message(chat_id=admin_id, text="✅ Bot ishga tushdi!")
        except:
            pass

    # Routerlar (tartib muhim!)
    dp.include_routers(
        start_router,    # 1. /start
        savol_router,    # 2. Savol callbacklari
        payment_router,  # 3. To'lov callbacklari
        admin_router,    # 4. Admin panel
    )

    # Nurture 24 soatdan keyin ishlaydi (background task)
    asyncio.create_task(nurture_xabar_yuborish(bot))

    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"Xato: {e}")