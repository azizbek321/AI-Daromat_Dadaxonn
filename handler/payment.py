from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext

from db.database import set_tolov, get_user
from states.state import PaymentState
from buttonus.tugmalar import admin_tasdiqlash, guruh_tugma
from config.malumot import (
    ADMINS, KARTA_RAQAM, KARTA_EGASI,
    NARX, GURUH_LINK, ADMIN_USERNAME
)

payment_router = Router()


# ==============================
# "SOTIB OLAMAN" BOSILDI
# ==============================
@payment_router.callback_query(F.data == "sotib_olaman")
async def tolov_malumot(callback: CallbackQuery, state: FSMContext):
    await state.set_state(PaymentState.chek_kutish)
    set_tolov(callback.from_user.id, "kutilmoqda")

    await callback.message.answer(
        text=(
            "Zo'r tanlov! 💪\n\n"
            "To'lov quyidagi karta raqamiga:\n\n"
            f"💳 <code>{KARTA_RAQAM}</code>\n"
            f"👤 {KARTA_EGASI}\n\n"
            f"💰 Summa: <b>{NARX:,} so'm</b>\n\n"
            "To'lovni amalga oshirgach —\n"
            "chekni (screenshot) shu yerga yuboring 📸\n\n"
            "Admin 15 daqiqada tekshirib, guruhga qo'shadi ✅"
        ),
        parse_mode="HTML"
    )


# ==============================
# CHEK RASM KELDI
# ==============================
@payment_router.message(PaymentState.chek_kutish, F.photo)
async def chek_qabul(message: Message, state: FSMContext):
    user = message.from_user
    photo = message.photo[-1].file_id

    # Adminga yuborish
    caption = (
        f"💳 Yangi to'lov cheki!\n\n"
        f"👤 Ismi: {user.full_name}\n"
        f"🆔 ID: {user.id}\n"
        f"📎 @{user.username or 'username yoq'}"
    )

    for admin_id in ADMINS:
        try:
            await message.bot.send_photo(
                chat_id=admin_id,
                photo=photo,
                caption=caption,
                reply_markup=admin_tasdiqlash(user.id)
            )
        except:
            pass

    await message.answer(
        text=(
            "✅ Chek qabul qilindi!\n\n"
            "Admin tekshirib, tez orada guruhga qo'shadi.\n"
            "Odatda 15 daqiqa ichida 🕐"
        )
    )


# ==============================
# "SAVOL BOR" BOSILDI
# ==============================
@payment_router.callback_query(F.data == "savol_bor")
async def savol_bor(callback: CallbackQuery):
    await callback.message.answer(
        text=(
            "Albatta, savol bering! 😊\n\n"
            "Admin tez orada javob beradi.\n"
            f"Odatda 30 daqiqa ichida 👇\n\n"
            f"{ADMIN_USERNAME}"
        )
    )


# ==============================
# ADMIN — TASDIQLASH
# ==============================
@payment_router.callback_query(F.data.startswith("admin_ok_"))
async def admin_ok(callback: CallbackQuery):
    user_id = int(callback.data.replace("admin_ok_", ""))
    set_tolov(user_id, "tasdiqlandi")

    # Foydalanuvchiga xabar
    await callback.bot.send_message(
        chat_id=user_id,
        text=(
            "🎉 TABRIKLAYMAN!\n\n"
            "Siz rasman \"AI Daromad\" oilasiga qo'shildingiz!\n\n"
            "Quyidagi tugmani bosing — yopiq guruhga o'ting 👇"
        ),
        reply_markup=guruh_tugma(GURUH_LINK)
    )

    await callback.message.edit_caption(
        caption=callback.message.caption + "\n\n✅ TASDIQLANDI",
    )
    await callback.answer("✅ Tasdiqlandi!")


# ==============================
# ADMIN — RAD ETISH
# ==============================
@payment_router.callback_query(F.data.startswith("admin_rad_"))
async def admin_rad(callback: CallbackQuery):
    user_id = int(callback.data.replace("admin_rad_", ""))
    set_tolov(user_id, "rad")

    await callback.bot.send_message(
        chat_id=user_id,
        text=(
            "❌ Afsuski, to'lovingiz tasdiqlanmadi.\n\n"
            "Muammo bo'lsa admin bilan bog'laning:\n"
            f"{ADMIN_USERNAME}"
        )
    )

    await callback.message.edit_caption(
        caption=callback.message.caption + "\n\n❌ RAD ETILDI",
    )
    await callback.answer("❌ Rad etildi!")