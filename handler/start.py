# from aiogram import Router , F
# from aiogram.types import Message
# from aiogram.filters import CommandStart
# from aiogram.fsm.context import FSMContext

# from db.database import add_user
# from buttonus.tugmalar import savol_1_menu
# from config.malumot import ADMINS

# start_router = Router()


# @start_router.message(CommandStart())
# async def start_handler(message: Message, state: FSMContext):
#     await state.clear()

#     user = message.from_user
#     add_user(user.id, user.full_name, user.username or "")

#     # Adminga xabar
#     user_info = (
#         f"👤 Yangi foydalanuvchi!\n\n"
#         f"Ismi: {user.full_name}\n"
#         f"ID: {user.id}\n"
#         f"Username: @{user.username}"
#     )
#     for admin_id in ADMINS:
#         try:
#             await message.bot.send_message(chat_id=admin_id, text=user_info)
#         except:
#             pass

#     # Video yoki rasm (video fayl ID ni botga yuklab oling)
#     # await message.answer_video(video="SIZNING_VIDEO_FILE_ID")

#     await message.answer(
#         text=(
#             "Salom! 👋\n\n"
#             "Videoni tomosha qiling — 60 sekund vaqtingiz bor.\n"
#             "Bu xabar hayotingizni o'zgartirishi mumkin.\n\n"
#             "━━━━━━━━━━━━━━━\n"
#             "🎬 <b>Mening hikoyam:</b>\n\n"
#             "Bir yil oldin men ham xuddi Siz kabi edim —\n"
#             "ish bor, lekin maosh yetmaydi.\n\n"
#             "Keyin AI bilan video yasashni o'rgandim.\n"
#             "Birinchi oyda <b>300 dollar</b> topdim.\n"
#             "Ikkinchi oyda — <b>800 dollar</b>.\n\n"
#             "Hozir bu kursni siz bilan ulashmoqchiman.\n\n"
#             "Keling avval tanishamiz! 🤝\n\n"
#             "⬇️ Quyidagi savolga javob bering:"
#         ),
#         parse_mode="HTML"
#     )

#     await message.answer(
#         text=(
#             "💬 Hozirda qandaydir daromad manbaingiz bormi?"
#         ),
#         reply_markup=savol_1_menu
#     )



# @start_router.message(F.video)
# async def video_id_ol(message: Message):
#     await message.answer(f"File ID: {message.video.file_id}")



























from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext

from db.database import add_user
from buttonus.tugmalar import savol_1_menu
from config.malumot import ADMINS, VIDEO_FILE_ID

start_router = Router()


# ==============================
# VIDEO FILE_ID OLISH (vaqtincha)
# ==============================
@start_router.message(F.video)
async def video_id_ol(message: Message):
    await message.answer(f"✅ File ID:\n<code>{message.video.file_id}</code>", parse_mode="HTML")


# ==============================
# /START
# ==============================
@start_router.message(CommandStart())
async def start_handler(message: Message, state: FSMContext):
    await state.clear()

    user = message.from_user
    add_user(user.id, user.full_name, user.username or "")

    # Adminga xabar
    user_info = (
        f"👤 Yangi foydalanuvchi!\n\n"
        f"Ismi: {user.full_name}\n"
        f"ID: {user.id}\n"
        f"Username: @{user.username}"
    )
    for admin_id in ADMINS:
        try:
            await message.bot.send_message(chat_id=admin_id, text=user_info)
        except:
            pass

    # Video yuborish
    await message.answer_video(
        video=VIDEO_FILE_ID,
        caption=(
            "Salom! 👋\n\n"
            "Videoni tomosha qiling — 60 sekund vaqtingiz bor.\n"
            "Bu xabar hayotingizni o'zgartirishi mumkin.\n\n"
            "⬇️ Video ko'rgach, quyidagi tugmani bosing"
        )
    )

    # Savol 1
    await message.answer(
        text="💬 Hozirda qandaydir daromad manbaingiz bormi?",
        reply_markup=savol_1_menu
    )