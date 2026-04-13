import logging
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "8107809008:AAGMipr77y6_4HMYF5rFXI0NHUv5lQQ5wns"
BOT_USERNAME = "@KinoBunker_robot"
NEWS_CHANNEL = "@KinoBunkerNews"

bot = Bot(token=TOKEN)
dp = Dispatcher()

KANALLAR = [
    {"id": "@UZSportLife", "name": "UZSportLife", "url": "https://t.me/UZSportLife"},
    {"id": "@ZavqliMUZ", "name": "ZavqliMUZ", "url": "https://t.me/ZavqliMUZ"},
    {"id": "@kinobunker_uz", "name": "kinobunker_uz", "url": "https://t.me/kinobunker_uz"}
]

kanal_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
                        [InlineKeyboardButton(text=f"✅ {kanal['name']}", url=kanal["url"])]
                        for kanal in KANALLAR
                    ] + [[InlineKeyboardButton(text="🔄 Obunani tekshirish", callback_data="check_sub")]]
)

movies = {
    "1": {
        "name": "Dahshatli masxaraboz 2016 ",
        "file_id": "https://t.me/nabiyevichplaylist/17",
        "language": "O‘zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "2": {
        "name": "Qabr la'nati 2024 1080p",
        "file_id": "https://t.me/nabiyevichplaylist/18",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "3": {
        "name": "Demetraning so’nggi sayohati",
        "file_id": "https://t.me/nabiyevichplaylist/19",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "4": {
        "name": "olikxona-kadavr",
        "file_id": "https://t.me/nabiyevichplaylist/20",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "5": {
        "name": "Демон внутри",
        "file_id": "https://t.me/nabiyevichplaylist/21",
        "language": "Rus tilida",
        "downloads": 0,
        "format": "480p"

    },
    "6": {
        "name": "волчья-яма-2",
        "file_id": "https://t.me/nabiyevichplaylist/22",
        "language": "Rus tilida",
        "downloads": 0,
        "format": "780p"

    },
    "7": {
        "name": "волчья яма",
        "file_id": "https://t.me/nabiyevichplaylist/23",
        "language": "Rus tilida",
        "downloads": 0,
        "format": "480p"

    },
    "8": {
        "name": "Тёмные небеса (мрачные небеса)",
        "file_id": "https://t.me/nabiyevichplaylist/25",
        "language": "rus tilida",
        "downloads": 0,
        "format": "480p"

    },

    "10": {
        "name": "qonli-sport",
        "file_id": "https://t.me/nabiyevichplaylist/27",
        "language": "o'zbek tilida",
        "downloads": 0,
        "format": "1080p"

    },
    "11": {
        "name": "shanxaylik-shovvoz   ",
        "file_id": "https://t.me/nabiyevichplaylist/28",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "780p"

    },
    "12": {
        "name": "Зло 2018",
        "file_id": "https://t.me/nabiyevichplaylist/29",
        "language": "Rus tilida",
        "downloads": 0,
        "format": "740p"
    },
    "13": {
        "name": "Azroil 2024",
        "file_id": "https://t.me/nabiyevichplaylist/30",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "740p"
    },
    "14": {
        "name": "Noto'g'ri burilish",
        "file_id": "https://t.me/nabiyevichplaylist/31",
        "language": "Rus tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "15": {
        "name": "Большой_Стэн",
        "file_id": "https://t.me/nabiyevichplaylist/32",
        "language": "Rus tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "16": {
        "name": "Astral 13-qavat",
        "file_id": "https://t.me/nabiyevichplaylist/33",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "17": {
        "name": "Morgdagi qotillik",
        "file_id": "https://t.me/nabiyevichplaylist/34",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "18": {
        "name": "40 qotil qiz",
        "file_id": "https://t.me/nabiyevichplaylist/35",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "19": {
        "name": "Qutbli ",
        "file_id": "https://t.me/nabiyevichplaylist/36",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "20": {
        "name": "parijdagi_sarguzashtlar_2009 ",
        "file_id": "https://t.me/nabiyevichplaylist/40",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "21": {
        "name": "teskari_hisob_480 ",
        "file_id": "https://t.me/nabiyevichplaylist/41",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "480p"
    },
    "22": {
        "name": "Garovdagi qiz 1",
        "file_id": "https://t.me/nabiyevichplaylist/42",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "23": {
        "name": "Garovdagilar 2",
        "file_id": "https://t.me/nabiyevichplaylist/43",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "24": {
        "name": "Garovdagilar 3",
        "file_id": "https://t.me/nabiyevichplaylist/44",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "25": {
        "name": "eltuvchi 1",
        "file_id": "https://t.me/nabiyevichplaylist/45",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "480p"
    },
    "26": {
        "name": "eltuvvchi 2",
        "file_id": "https://t.me/nabiyevichplaylist/46",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "480p"
    },
    "27": {
        "name": "Eltuvchi_3_2008",
        "file_id": "https://t.me/nabiyevichplaylist/47",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "480p"
    },
    "28": {
        "name": "Shaft ",
        "file_id": "https://t.me/nabiyevichplaylist/48",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "29": {
        "name": "Yura davri dunyosi-3",
        "file_id": "https://t.me/nabiyevichplaylist/49",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "30": {
        "name": "yana_bir_zarba",
        "file_id": "https://t.me/nabiyevichplaylist/50",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "780p"
    },
    "31": {
        "name": "ongbak1",
        "file_id": "https://t.me/nabiyevichplaylist/51",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "32": {
        "name": "ongbak2",
        "file_id": "https://t.me/nabiyevichplaylist/52",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "33": {
        "name": "ongbak3",
        "file_id": "https://t.me/nabiyevichplaylist/53",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "780p"
    },
    "34": {
        "name": "sijjin_7",
        "file_id": "https://t.me/nabiyevichplaylist/54",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "35": {
        "name": "Bedlend ovchilari 2023",
        "file_id": "https://t.me/nabiyevichplaylist/55",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "720p"
    },
    "36": {
        "name": "ajdargururi-1",
        "file_id": "https://t.me/nabiyevichplaylist/56",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "37": {
        "name": "ajdar-gururi-2",
        "file_id": "https://t.me/nabiyevichplaylist/57",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "38": {
        "name": "ajal nishii hd",
        "file_id": "https://t.me/nabiyevichplaylist/58",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "39": {
        "name": "Shayton talvasasi",
        "file_id": "https://t.me/nabiyevichplaylist/59",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "40": {
        "name": "Qabr la'nati 2024 ",
        "file_id": "https://t.me/nabiyevichplaylist/60",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "41": {
        "name": "Odamxo'rlar",
        "file_id": "https://t.me/nabiyevichplaylist/61",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "780p"
    },
    "42": {
        "name": "kuzatuvchi",
        "file_id": "https://t.me/nabiyevichplaylist/62",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "43": {
        "name": "Murosasiz",
        "file_id": "https://t.me/nabiyevichplaylist/64",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "780p"
    },
    "44": {
        "name": "Hellboy 1",
        "file_id": "https://t.me/nabiyevichplaylist/65",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "720p"
    },
    "45": {
        "name": "Hellboy 2",
        "file_id": "https://t.me/nabiyevichplaylist/66",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "720p"
    },
    "46": {
        "name": "Hellboy 3",
        "file_id": "https://tme/nabiyevichplaylist/67",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "47": {
        "name": "Hellboy 4",
        "file_id": "https://t.me/nabiyevichplaylist/68",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },
    "48": {
        "name": "Arvohlar_Patruli",
        "file_id": "https://t.me/nabiyevichplaylist/69",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "780p"
    }, "49": {
        "name": "Marmelad",
        "file_id": "https://t.me/nabiyevichplaylist/70",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    }, "50": {
        "name": "Qotillar o'yini 2024 ",
        "file_id": "https://t.me/nabiyevichplaylist/71",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    }, "51": {
        "name": "Jinlar shahzodasi 2023",
        "file_id": "https://t.me/nabiyevichplaylist/72",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    }, "52": {
        "name": "Adelning sarguzashtlari",
        "file_id": "https://t.me/nabiyevichplaylist/73",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    }, "53": {
        "name": "Bankni o'marish ",
        "file_id": "https://t.me/nabiyevichplaylist/74",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    }, "54": {
        "name": "katta_oyin",
        "file_id": "https://t.me/nabiyevichplaylist/75",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "780p"
    }, "55": {
        "name": "O'g'rilar izidan ",
        "file_id": "https://t.me/nabiyevichplaylist/76",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    }, "56": {
        "name": "Ajina Tog'",
        "file_id": "https://t.me/nabiyevichplaylist/77",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    }, "57": {
        "name": "",
        "file_id": "https://t.me/nabiyevichplaylist/78",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": ""
    }, "58": {
        "name": "U 2017 ",
        "file_id": "https://t.me/nabiyevichplaylist/79",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    }, "59": {
        "name": "U 2 2019 ",
        "file_id": "https://t.me/nabiyevichplaylist/79",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "720p"
    }, "60": {
        "name": "Eltuvchi ",
        "file_id": "https://t.me/nabiyevichplaylist/80",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    }, "61": {
        "name": "Muqaddima 2010",
        "file_id": "https://t.me/nabiyevichplaylist/81",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    }, "62": {
        "name": "Alfa",
        "file_id": "https://t.me/nabiyevichplaylist/82",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    }, "63": {
        "name": "APGREYD",
        "file_id": "https://t.me/nabiyevichplaylist/83",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "720p"
    },"64": {
        "name": "ERAMIZDAN_O'N_MING_YIL_OLDIN",
        "file_id": "https://t.me/nabiyevichplaylist/84",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "720p"
    },"65": {
        "name": "Moloch",
        "file_id": "https://t.me/nabiyevichplaylist/85",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },"66": {
        "name": "QORONG'ULIK_QUTBLARI",
        "file_id": "https://t.me/nabiyevichplaylist/86",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "720p"
    },"67": {
        "name": "SURATCHI",
        "file_id": "https://t.me/nabiyevichplaylist/87",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },"68": {
        "name": "Muqaddas_Zamin",
        "file_id": "https://t.me/nabiyevichplaylist/88",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },"69": {
        "name": "sharpalar_mamlakati",
        "file_id": "https://t.me/nabiyevichplaylist/89",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "720p"
    },"70": {
        "name": "Uch_X_3",
        "file_id": "https://t.me/nabiyevichplaylist/90",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "720p"
    },"71": {
        "name": "Professional",
        "file_id": "https://t.me/nabiyevichplaylist/91",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },"72": {
        "name": "SOKIN_HUDUD_1",
        "file_id": "https://t.me/nabiyevichplaylist/92",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },"73": {
        "name": "Ovchi_Kreyn",
        "file_id": "https://t.me/nabiyevichplaylist/93",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },"74": {
        "name": "QOTILLIK_UCHUN_3_KUN",
        "file_id": "https://t.me/nabiyevichplaylist/94",
        "language": "O'zbek tilida",
        "downloads": 0,
        "format": "1080p"
    },"": {
        "name": "",
        "file_id": "",
        "language": "",
        "downloads": 0,
        "format": ""
    },
}



async def check_user_subscription(user_id):
    obuna_bolmagan_kanallar = []
    for kanal in KANALLAR:
        try:
            member = await bot.get_chat_member(kanal["id"], user_id)
            if member.status not in ["member", "administrator", "creator"]:
                obuna_bolmagan_kanallar.append(kanal)
        except Exception as e:
            logging.warning(f"Obuna tekshirishda xatolik: {e}")
            obuna_bolmagan_kanallar.append(kanal)

    return obuna_bolmagan_kanallar


@dp.message(CommandStart())
async def start(message: Message):
    user_id = message.from_user.id
    obuna_bolmagan_kanallar = await check_user_subscription(user_id)

    if not obuna_bolmagan_kanallar:
        await message.answer("✅ Siz barcha kanallarga obuna bo‘lgansiz! Botdan foydalanishingiz mumkin.")
    else:
        buttons = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text=f"✅ {kanal['name']}", url=kanal["url"])]
                for kanal in obuna_bolmagan_kanallar
            ] + [[InlineKeyboardButton(text="🔄 Obunani tekshirish", callback_data="check_sub")]]
        )

        await message.answer("❌ Quyidagi kanallarga obuna bo‘lishingiz kerak!", reply_markup=buttons)


@dp.callback_query(F.data == "check_sub")
async def check_subscription(callback_query: CallbackQuery):
    user_id = callback_query.from_user.id
    obuna_bolmagan_kanallar = await check_user_subscription(user_id)

    if not obuna_bolmagan_kanallar:
        await callback_query.message.edit_text("✅ Siz barcha kanallarga obuna bo‘lgansiz! Botdan foydalanishingiz mumkin.")
    else:
        buttons = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text=f"✅ {kanal['name']}", url=kanal["url"])]
                for kanal in obuna_bolmagan_kanallar
            ] + [[InlineKeyboardButton(text="🔄 Obunani tekshirish", callback_data="check_sub")]]
        )
        await callback_query.message.edit_text("❌ Quyidagi kanallarga obuna bo‘lishingiz kerak!", reply_markup=buttons)


@dp.message()
async def get_movie(message: Message):
    if message.text is None:
        return  # Xatolikni oldini olish uchun

    user_id = message.from_user.id
    obuna_bolmagan_kanallar = await check_user_subscription(user_id)

    if obuna_bolmagan_kanallar:  # Agar foydalanuvchi obuna bo'lmagan kanallar bo'lsa
        buttons = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text=f"✅ {kanal['name']}", url=kanal["url"])]
                for kanal in obuna_bolmagan_kanallar
            ] + [[InlineKeyboardButton(text="🔄 Obunani tekshirish", callback_data="check_sub")]]
        )
        await message.answer("❌ Siz hali ham barcha kanallarga obuna bo‘lmadingiz! Iltimos, quyidagi kanallarga obuna bo‘ling.", reply_markup=buttons)
        return

    movie_code = message.text.strip()
    if movie_code in movies:
        movie = movies[movie_code]
        movie["downloads"] += 1  # Ko‘rishlar sonini oshirish

        caption = (
            f"🎬 {movie['name']}\n"
            f"📌 Dublaj: {movie['language']}\n"
            f"📥 Yuklab olingan: {movie['downloads']} marta\n"
            f"📼 Format: {movie['format']}\n"
            f"👁 Ko‘rilgan: {movie['downloads']} marta\n\n"
            f"🤖 Bot orqali ko‘proq kinolar: {BOT_USERNAME}"
        )
        share_button = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="📤 Ulashish", switch_inline_query=movie_code)],
                [InlineKeyboardButton(text="📢 Bot yangiliklari", url=f"https://t.me/{NEWS_CHANNEL[1:]}")]
            ]
        )
        await message.answer_video(video=movie["file_id"], caption=caption, reply_markup=share_button)
    else:
        await message.answer("❌ Bunday kodga mos kino topilmadi.")


async def main():
    logging.basicConfig(level=logging.INFO)
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
