from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


# ==============================
# SAVOL 1 — Daromad
# ==============================
savol_1_menu = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(
            text="✅ Ha, bor — lekin ko'paytirmoqchiman",
            callback_data="s1_bor"
        )
    ],
    [
        InlineKeyboardButton(
            text="🚀 Yo'q — yangi boshlaяpman",
            callback_data="s1_yoq"
        )
    ]
])


# ==============================
# SAVOL 2 — Vaqt
# ==============================
savol_2_menu = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="⚡️ 1-2 soat", callback_data="s2_1_2"),
        InlineKeyboardButton(text="🔥 3-5 soat", callback_data="s2_3_5")
    ],
    [
        InlineKeyboardButton(text="💎 5 soatdan ko'p", callback_data="s2_5plus")
    ]
])


# ==============================
# SAVOL 3 — Maqsad
# ==============================
savol_3_menu = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(
            text="💰 Qo'shimcha daromad topish",
            callback_data="s3_qoshimcha"
        )
    ],
    [
        InlineKeyboardButton(
            text="🔄 Asosiy ishimni o'zgartirish",
            callback_data="s3_almashtirish"
        )
    ],
    [
        InlineKeyboardButton(
            text="📈 O'z biznesimni ochish",
            callback_data="s3_biznes"
        )
    ]
])


# ==============================
# TAKLIF TUGMALARI
# ==============================
taklif_menu = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(
            text="💳 Hozir Sotib Olaman",
            callback_data="sotib_olaman"
        )
    ],
    [
        InlineKeyboardButton(
            text="❓ Savolim bor",
            callback_data="savol_bor"
        )
    ]
])


# ==============================
# NURTURE TUGMALARI
# ==============================
nurture_menu = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(
            text="💳 Hozir Qo'shilaman",
            callback_data="sotib_olaman"
        )
    ],
    [
        InlineKeyboardButton(
            text="📞 Savolim bor",
            callback_data="savol_bor"
        )
    ]
])


# ==============================
# GURUHGA KIRISH
# ==============================
def guruh_tugma(link: str):
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🚀 Guruhga Kirish →",
                url=link
            )
        ]
    ])


# ==============================
# ADMIN — CHEKNI TASDIQLASH
# ==============================
def admin_tasdiqlash(user_id: int):
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="✅ Tasdiqlash",
                callback_data=f"admin_ok_{user_id}"
            ),
            InlineKeyboardButton(
                text="❌ Rad etish",
                callback_data=f"admin_rad_{user_id}"
            )
        ]
    ])


# ==============================
# ADMIN PANEL
# ==============================
admin_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="📊 Statistika", callback_data="admin_stats")],
    [InlineKeyboardButton(text="📨 Broadcast", callback_data="admin_broadcast")],
    [InlineKeyboardButton(text="👥 To'lov kutayotganlar", callback_data="admin_pending")]
])