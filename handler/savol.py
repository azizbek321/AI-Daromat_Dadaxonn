from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext

from db.database import save_answer
from states.state import LeadState
from buttonus.tugmalar import savol_2_menu, savol_3_menu

savol_router = Router()


# ==============================
# SAVOL 1 JAVOB
# ==============================
@savol_router.callback_query(F.data.in_({"s1_bor", "s1_yoq"}))
async def savol_1_javob(callback: CallbackQuery, state: FSMContext):
    javob = "Ha, bor" if callback.data == "s1_bor" else "Yo'q"
    save_answer(callback.from_user.id, "daromad", javob)

    await callback.message.edit_text(
        text=(
            "Zo'r! Demak motivatsiya bor 💪\n\n"
            "⏰ Kuniga taxminan qancha bo'sh vaqtingiz bor?"
        ),
        reply_markup=savol_2_menu
    )


# ==============================
# SAVOL 2 JAVOB
# ==============================
@savol_router.callback_query(F.data.in_({"s2_1_2", "s2_3_5", "s2_5plus"}))
async def savol_2_javob(callback: CallbackQuery, state: FSMContext):
    vaqt_map = {
        "s2_1_2": "1-2 soat",
        "s2_3_5": "3-5 soat",
        "s2_5plus": "5 soatdan ko'p"
    }
    javob = vaqt_map[callback.data]
    save_answer(callback.from_user.id, "vaqt", javob)

    await callback.message.edit_text(
        text=(
            "Ajoyib! Oxirgi savol:\n\n"
            "🎯 Asosiy maqsadingiz nima?"
        ),
        reply_markup=savol_3_menu
    )


# ==============================
# SAVOL 3 JAVOB — testimonials + taklif
# ==============================
@savol_router.callback_query(F.data.in_({"s3_qoshimcha", "s3_almashtirish", "s3_biznes"}))
async def savol_3_javob(callback: CallbackQuery, state: FSMContext):
    maqsad_map = {
        "s3_qoshimcha": "Qo'shimcha daromad",
        "s3_almashtirish": "Ishni almashtirish",
        "s3_biznes": "O'z biznesini ochish"
    }
    javob = maqsad_map[callback.data]
    save_answer(callback.from_user.id, "maqsad", javob)

    await callback.message.edit_text(
        text=(
            "Rahmat! Sizga bir narsa ko'rsatay 👇\n\n"
            "━━━━━━━━━━━━━━━\n"
            "⭐️ <b>Sardor, 24 yosh:</b>\n"
            "Kursdan oldin hech narsa bilmas edim.\n"
            "3 haftada birinchi 200$ topdim.\n"
            "Hozir oyiga 600-800$ ishlayman.\n\n"
            "━━━━━━━━━━━━━━━\n"
            "⭐️ <b>Nilufar, 31 yosh:</b>\n"
            "Ikki bola bilan uyda o'tirardim.\n"
            "Hozir kuniga 2-3 soat ishlab,\n"
            "oyiga 1.2 mln so'm qo'shimcha daromad olaman.\n\n"
            "━━━━━━━━━━━━━━━\n"
            "⭐️ <b>Jasur, 19 yosh:</b>\n"
            "Talabaman, stipendiya yetmaydi.\n"
            "Kurs tugagach freelance platformada\n"
            "3 ta mijoz topdim — oyiga 400$.\n"
            "━━━━━━━━━━━━━━━\n\n"
            "Ular ham xuddi Siz kabi boshlagan edi 👆"
        ),
        parse_mode="HTML"
    )

    # Taklif xabari
    from buttonus.tugmalar import taklif_menu
    await callback.message.answer(
        text=(
            "Endi eng muhim qism 👇\n\n"
            "🎓 <b>\"AI DAROMAD\" KURSI</b>\n\n"
            "✅ AI bilan video yaratish (boshlang'ichdan)\n"
            "✅ Freelance platformalarda mijoz topish\n"
            "✅ Oyiga 300-1000$ ishlash tizimi\n"
            "✅ Yopiq Telegram guruh (doim yordam)\n"
            "✅ Bonus: 50 ta tayyor prompt shablon\n\n"
            "━━━━━━━━━━━━━━━\n"
            "💸 Asl narx: <s>1 500 000 so'm</s>\n"
            "🔥 <b>BUGUN: 499 000 so'm</b>\n\n"
            "⏰ Bu narx faqat 24 soat!\n"
            "🪑 Qolgan o'rinlar: 12 ta\n"
            "━━━━━━━━━━━━━━━\n\n"
            "Hozir qo'shilsangiz — BONUS:\n"
            "🎁 \"Birinchi mijozni qanday topaman\" — video dars"
        ),
        reply_markup=taklif_menu,
        parse_mode="HTML"
    )