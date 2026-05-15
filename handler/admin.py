from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from db.database import get_stats, get_all_users
from buttonus.tugmalar import admin_menu
from config.malumot import ADMINS

admin_router = Router()


def admin_filter(user_id: int) -> bool:
    return user_id in ADMINS


# ==============================
# /admin KOMANDA
# ==============================
@admin_router.message(Command("admin"))
async def admin_panel(message: Message):
    if not admin_filter(message.from_user.id):
        return

    await message.answer(
        text="🔐 Admin panel",
        reply_markup=admin_menu
    )


# ==============================
# STATISTIKA
# ==============================
@admin_router.callback_query(F.data == "admin_stats")
async def statistika(callback: CallbackQuery):
    if not admin_filter(callback.from_user.id):
        return

    stats = get_stats()
    await callback.message.edit_text(
        text=(
            "📊 <b>Statistika</b>\n\n"
            f"👥 Jami foydalanuvchilar: {stats['total']}\n"
            f"🆕 Bugun qo'shildi: {stats['today']}\n"
            f"💳 Sotib oldi: {stats['sotilgan']}"
        ),
        reply_markup=admin_menu,
        parse_mode="HTML"
    )


# ==============================
# BROADCAST
# ==============================
@admin_router.callback_query(F.data == "admin_broadcast")
async def broadcast_start(callback: CallbackQuery, state: FSMContext):
    if not admin_filter(callback.from_user.id):
        return

    from states.state import LeadState
    await callback.message.edit_text(
        "📨 Yubormoqchi bo'lgan xabarni yozing:"
    )
    await state.set_state("broadcast")


@admin_router.message(F.text, lambda msg: msg.from_user.id in ADMINS)
async def broadcast_yuborish(message: Message, state: FSMContext):
    current = await state.get_state()
    if current != "broadcast":
        return

    users = get_all_users()
    muvaffaq = 0
    for user_id in users:
        try:
            await message.bot.send_message(chat_id=user_id, text=message.text)
            muvaffaq += 1
        except:
            pass

    await state.clear()
    await message.answer(
        f"✅ Xabar {muvaffaq}/{len(users)} foydalanuvchiga yuborildi."
    )