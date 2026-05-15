import asyncio
from aiogram import Bot
from db.database import get_all_users, get_user
from buttonus.tugmalar import nurture_menu


async def nurture_xabar_yuborish(bot: Bot):
    """
    Bot ishga tushgandan 24 soat keyin
    sotib olmagan userlarga xabar yuboradi
    """
    await asyncio.sleep(86400)  # 24 soat = 86400 sekund

    users = get_all_users()

    for user_id in users:
        user = get_user(user_id)
        if not user:
            continue

        # user[6] = tolov_holati
        tolov_holati = user[6]

        if tolov_holati == "yoq":
            try:
                await bot.send_message(
                    chat_id=user_id,
                    text=(
                        "Hali o'ylab ko'ryapsizmi? 🤔\n\n"
                        "Tushunaman — katta qaror.\n\n"
                        "Lekin bir narsani o'ylab ko'ring:\n"
                        "Keyingi 6 oyda nima o'zgaradi\n"
                        "hozirgi yo'lda davom etsangiz?\n\n"
                        "Jasur ham ikkilangan edi.\n"
                        "\"Pul yo'q\" deb o'ylagan edi.\n"
                        "Hozir oyiga 400$ ishlaydi.\n\n"
                        "⏰ Chegirma bugun yakunlanadi.\n"
                        "O'rin qolmasa — asl narxda bo'ladi."
                    ),
                    reply_markup=nurture_menu
                )
            except:
                pass