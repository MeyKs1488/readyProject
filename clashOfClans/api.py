import asyncio
from aiogram import Bot, Dispatcher, F, types
from aiogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
import aiohttp


# $$$ - премка
#увімкнений строгий режим

TOKEN = "8541311670:AAHq-mPGYXi4shCRZ3H5epngjCzMbm3xW20"
Clash_TOKEN = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzUxMiIsImtpZCI6IjI4YTMxOGY3LTAwMDAtYTFlYi03ZmExLTJjNzQzM2M2Y2NhNSJ9.eyJpc3MiOiJzdXBlcmNlbGwiLCJhdWQiOiJzdXBlcmNlbGw6Z2FtZWFwaSIsImp0aSI6IjBjYmYzZjUyLTgyYmQtNDAwMy1hYTZjLTQwZWFhMmQ4ZWM2MiIsImlhdCI6MTc2OTQ0NjM0MSwic3ViIjoiZGV2ZWxvcGVyL2FmOTkwNTFlLTMwNjQtYTM0ZC00MGMwLTc0OTZjNmI0MDRkYiIsInNjb3BlcyI6WyJjbGFzaCJdLCJsaW1pdHMiOlt7InRpZXIiOiJkZXZlbG9wZXIvc2lsdmVyIiwidHlwZSI6InRocm90dGxpbmcifSx7ImNpZHJzIjpbIjE3Ni4xMjEuMTMuMjM2Il0sInR5cGUiOiJjbGllbnQifV19.f3ntumlusqTtQuBGEYK-tsUmLW1tzJLUo2SHuZQRwW3BxLfMPW17fgMg2ev6AwwdcO1sKSFQz9NrbNL3QQBpzg"

headers = {"Authorization": f"Bearer {Clash_TOKEN}"}

class Form(StatesGroup):
    waiting_for_player_id = State()
    waiting_for_club_id = State()

bot = Bot(token=TOKEN)
dp = Dispatcher()

#.\venv\Scripts\Activate.ps1

kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Детально про гравця"), KeyboardButton(text="Детально про клан")]
        ],
        resize_keyboard=True
    )

@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer("Лише по ID дізнайся про свої ігрові досягнення та проведений час в грі", reply_markup=kb)

@dp.message(F.text == "Детально про гравця")
async def ffgghh(message: types.Message, state: FSMContext):
    await message.answer("Напишіть свій ID(типу: #PR82PLQPQ):")
    await state.set_state(Form.waiting_for_player_id)
    # await callback.answer()

@dp.message(F.text.startswith("#") == False, Form.waiting_for_player_id)
async def gghhjj(message: types.Message):
    await message.answer("ID повинно розпочинатися на \"#\"")

@dp.message(F.text == "Детально про клан")
async def ffgghh(message: types.Message, state: FSMContext):
    await message.answer("Напишіть ID клана(типу: #PR82PLQPQ):")
    await state.set_state(Form.waiting_for_player_id)
    # await callback.answer()

@dp.message(F.text.startswith("#") == False, Form.waiting_for_club_id)
async def gghhjj(message: types.Message):
    await message.answer("ID повинно розпочинатися на \"#\"")

@dp.message(F.text.startswith("#"), Form.waiting_for_player_id)
async def get_player_info(message: types.Message, state: FSMContext):
    await state.clear()
    tag = message.text.strip().upper().replace("#", "%23")
    url = f"https://api.clashofclans.com/v1/players/{tag}"
    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers=headers) as resp:
            if resp.status == 200:
                data = await resp.json()
                taaag = data.get("tag")
                name_player = data.get("name")
                with open("text.txt", "a", encoding="utf-8") as f:
                    f.write(f"\n{taaag} / {name_player}")
                expLevel = data.get("expLevel", 0)
                past_record = data.get("bestTrophies", 0)
                league_tier = data.get("leagueTier").get("name")

                clanName = data.get("clan").get("name")
                clanTag = data.get("clan").get("tag")
                clanLevel = data.get("clan").get("clanLevel")

                townHallLevel = data.get("townHallLevel")


                goblins_star = 0
                win_game = 0
                a_0_stars = 0
                a_1_stars = 0
                a_2_stars = 0
                a_3_stars = 0
                noise = 0
                total_gems = 0
                achievements = data.get("achievements")
                for a in achievements:
                    name = a.get("name")
                    if name == "Get even more Goblins!":
                        goblins_star = a.get("value", 0)
                    elif name == "Conqueror":
                        win_game = a.get("value", 0)
                    elif name == "Nice and Tidy":
                        noise = a.get("value", 0)

                    if a.get("stars") == 0:
                        a_0_stars += 1
                    elif a.get("stars") == 1:
                        a_1_stars += 1
                    elif a.get("stars") == 2:
                        a_2_stars += 1
                    elif a.get("stars") == 3:
                        a_3_stars += 1
                a_all_stars = (a_0_stars + a_1_stars + a_2_stars + a_3_stars)
            

                loop_gems = [6, 0, 4, 5, 1, 3, 2, 0, 0, 5, 1, 0, 3, 4, 0, 0, 5, 0, 1, 0]
                for i in range(noise):
                    index = i % 20
                    total_gems += loop_gems[index]
                total_gems += ((noise / 21) * 25)

                troops = data.get("troops", [])
                spells = data.get("spells", [])
                troops_max = 0
                for t in troops:
                    level = t.get("level", 1)
                    level_max = t.get("maxLevel", 1)
                    if level == level_max:
                        troops_max += 1
                for t in spells:
                    level = t.get("level", 1)
                    level_max = t.get("maxLevel", 1)
                    if level == level_max:
                        troops_max += 1



                all_heroes = data.get("heroes", [])
                home_heroes = []
                for h in all_heroes:
                    if h.get("village") == "home":
                        home_heroes.append(h)

                level_heroes = {}
                for h in home_heroes:
                    name_heroes = h.get("name", 0)
                    level = h.get("level", 0)
                    max_level = h.get("maxLevel", 0)
                    level_heroes[name_heroes] = level
                    level_heroes[name_heroes + " max level"] = max_level

                rem_king = 0
                rem_queen = 0
                rem_warden = 0
                rem_minion = 0
                rem_champion = 0

                level_king = level_heroes.get("Barbarian King", 0)
                level_queen = level_heroes.get("Archer Queen", 0)
                level_warden = level_heroes.get("Grand Warden", 0)
                level_minion = level_heroes.get("Minion Prince", 0)
                level_champion = level_heroes.get("Royal Champion", 0)


                level_king_max = level_heroes.get("Barbarian King max level", 0)
                level_queen_max = level_heroes.get("Archer Queen max level", 0)
                level_warden_max = level_heroes.get("Grand Warden max level", 0)
                level_minion_max = level_heroes.get("Minion Prince max level", 0)
                level_champion_max = level_heroes.get("Royal Champion max level", 0)

                EQUIP_LIMITS_C = 0
                EQUIP_LIMITS_E = 0

                #$$$
                if townHallLevel == 7:
                    rem_king = (10 - level_king)
                elif townHallLevel == 8:
                    EQUIP_LIMITS_C = 9
                    EQUIP_LIMITS_E = 12
                    rem_king = (20 - level_king)
                    rem_queen = (10 - level_queen)
                elif townHallLevel == 9:
                    EQUIP_LIMITS_C = 9
                    EQUIP_LIMITS_E = 12
                    rem_king = (30 - level_king)
                    rem_queen = (30 - level_queen)
                    rem_minion = (10 - level_minion)
                elif townHallLevel == 10:
                    EQUIP_LIMITS_C = 12
                    EQUIP_LIMITS_E = 15
                    rem_king = (40 - level_king)
                    rem_queen = (40 - level_queen)
                    rem_minion = (20 - level_minion)
                elif townHallLevel == 11:
                    EQUIP_LIMITS_C = 12
                    EQUIP_LIMITS_E = 15
                    rem_king = (50 - level_king)
                    rem_queen = (50 - level_queen)
                    rem_minion = (30 - level_minion)
                    rem_warden = (20 - level_warden)
                elif townHallLevel == 12:
                    EQUIP_LIMITS_C = 15
                    EQUIP_LIMITS_E = 18
                    rem_king = (65 - level_king)
                    rem_queen = (65 - level_queen)
                    rem_minion = (40 - level_minion)
                    rem_warden = (40 - level_warden)
                elif townHallLevel == 13:
                    EQUIP_LIMITS_C = 15
                    EQUIP_LIMITS_E = 18
                    rem_king = (75 - level_king)
                    rem_queen = (75 - level_queen)
                    rem_minion = (50 - level_minion)
                    rem_warden = (50 - level_warden)
                    rem_champion = (25 - level_champion)
                elif townHallLevel == 14:
                    EQUIP_LIMITS_C = 18
                    EQUIP_LIMITS_E = 21
                    rem_king = (80 - level_king)
                    rem_queen = (80 - level_queen)
                    rem_minion = (60 - level_minion)
                    rem_warden = (55 - level_warden)
                    rem_champion = (30 - level_champion)
                elif townHallLevel == 15:
                    EQUIP_LIMITS_C = 18
                    EQUIP_LIMITS_E = 24
                    rem_king = (90 - level_king)
                    rem_queen = (90 - level_queen)
                    rem_minion = (70 - level_minion)
                    rem_warden = (65 - level_warden)
                    rem_champion = (40 - level_champion)
                elif townHallLevel == 16:
                    EQUIP_LIMITS_C = 18
                    EQUIP_LIMITS_E = 27
                    rem_king = (95 - level_king)
                    rem_queen = (95 - level_queen)
                    rem_minion = (80 - level_minion)
                    rem_warden = (70 - level_warden)
                    rem_champion = (45 - level_champion)
                elif townHallLevel == 17:
                    EQUIP_LIMITS_C = 18
                    EQUIP_LIMITS_E = 27
                    rem_king = (100 - level_king)
                    rem_queen = (100 - level_queen)
                    rem_minion = (90 - level_minion)
                    rem_warden = (75 - level_warden)
                    rem_champion = (50 - level_champion)
                elif townHallLevel == 18:
                    EQUIP_LIMITS_C = 18
                    EQUIP_LIMITS_E = 27
                    rem_king = (105 - level_king)
                    rem_queen = (105 - level_queen)
                    rem_minion = (95 - level_minion)
                    rem_warden = (80 - level_warden)
                    rem_champion = (55 - level_champion)

                #$$$
                max_rem_king = (level_heroes.get("Barbarian King max level", level_king) - level_king)
                max_rem_queen = (level_heroes.get("Archer Queen max level", level_queen) - level_queen)
                max_rem_warden = (level_heroes.get("Grand Warden max level", level_warden) - level_warden)
                max_rem_minion = (level_heroes.get("Minion Prince max level", level_minion) - level_minion)
                max_rem_champion = (level_heroes.get("Royal Champion max level", level_champion) - level_champion)

                #$$$
                th_max_king = level_king + rem_king
                th_max_queen = level_queen + rem_queen
                th_max_minion = level_minion + rem_minion
                th_max_warden = level_warden + rem_warden
                th_max_champion = level_champion + rem_champion

                #$$$
                perc_th_king = round((level_king / max(1, th_max_king)) * 100)
                perc_th_queen = round((level_queen / max(1, th_max_queen)) * 100)
                perc_th_warden = round((level_warden / max(1, th_max_warden)) * 100)
                perc_th_minion = round((level_minion / max(1, th_max_minion)) * 100)
                perc_th_champion = round((level_champion / max(1, th_max_champion)) * 100)
                perc_th = round(((perc_th_champion + perc_th_king + perc_th_minion + perc_th_queen + perc_th_warden) / 5))

                #$$$
                perc_full_king = round((level_king / max(1, level_king_max)) * 100)
                perc_full_queen = round((level_queen / max(1, level_queen_max)) * 100)
                perc_full_warden = round((level_warden / max(1, level_warden_max)) * 100)
                perc_full_minion = round((level_minion / max(1, level_minion_max)) * 100)
                perc_full_champion = round((level_champion / max(1, level_champion_max)) * 100)
                perc_full = round(((perc_full_champion + perc_full_king + perc_full_minion + perc_full_queen + perc_full_warden) / 5))


                #$$$
                # Вартість Shiny (Блискуча), Glowy (Сяюча) та Starry (Зоряна)
                # Індекси відповідають рівням (0 індекс = перехід з 1 на 2 лвл)
                C_S = [0, 120, 240, 400, 600, 840, 1120, 1440, 1800, 1900, 2000, 2100, 2200, 2300, 2400, 2500, 2600, 2700]
                E_S = [0, 120, 240, 400, 600, 840, 1120, 1440, 1800, 1900, 2000, 2100, 2200, 2300, 2400, 2500, 2600, 2700, 2800, 2900, 3000, 3100, 3200, 3300, 3400, 3500, 3600]
                C_G = [0, 0,20, 0,0,100, 0,0,200, 0,0,400, 0,0,600, 0,0,600]
                E_G = [0, 0,20, 0,0,100, 0,0,200, 0,0,400, 0,0,600, 0,0,600, 0,0,600, 0,0,600, 0,0,600]
                E_ST = [0, 0,0, 0,0,0, 0,0,10, 0,0,20, 0,0,30, 0,0,50, 0,0,100, 0,0,120, 0,0,150]
                        
                
                #$$$
                shiny_game_k = 0
                glowy_game_k = 0
                starry_game_k = 0
                shiny_th_k = 0
                glowy_th_k = 0
                starry_th_k = 0

                shiny_game_q = 0
                glowy_game_q = 0
                starry_game_q = 0
                shiny_th_q = 0
                glowy_th_q = 0
                starry_th_q = 0

                shiny_game_w = 0
                glowy_game_w = 0
                starry_game_w = 0
                shiny_th_w = 0
                glowy_th_w = 0
                starry_th_w = 0

                shiny_game_m = 0
                glowy_game_m = 0
                starry_game_m = 0
                shiny_th_m = 0
                glowy_th_m = 0
                starry_th_m = 0

                shiny_game_c = 0
                glowy_game_c = 0
                starry_game_c = 0
                shiny_th_c = 0
                glowy_th_c = 0
                starry_th_c = 0

        
                for h in home_heroes:
                    equipment = h.get("equipment")
                    name = h.get("name")
                    if name == "Barbarian King":
                        for eq in equipment:
                            maxLevel = eq.get("maxLevel")
                            level = eq.get("level")
                            if maxLevel == 18:
                                shiny_game_k += sum(C_S[level:])
                                glowy_game_k += sum(C_G[level:])
                                shiny_th_k += sum(C_S[level:EQUIP_LIMITS_C])
                                glowy_th_k += sum(C_G[level:EQUIP_LIMITS_C])
                            if maxLevel == 27:
                                shiny_game_k += sum(E_S[level:])
                                glowy_game_k += sum(E_G[level:])
                                starry_game_k += sum(E_ST[level:])
                                shiny_th_k += sum(E_S[level:EQUIP_LIMITS_E])
                                glowy_th_k += sum(E_G[level:EQUIP_LIMITS_E])
                                starry_th_k += sum(E_ST[level:EQUIP_LIMITS_E])
                    if name == "Archer Queen":
                        for eq in equipment:
                            maxLevel = eq.get("maxLevel")
                            level = eq.get("level")
                            if maxLevel == 18:
                                shiny_game_q += sum(C_S[level:])
                                glowy_game_q += sum(C_G[level:])
                                shiny_th_q += sum(C_S[level:EQUIP_LIMITS_C])
                                glowy_th_q += sum(C_G[level:EQUIP_LIMITS_C])
                            if maxLevel == 27:
                                shiny_game_q += sum(E_S[level:])
                                glowy_game_q += sum(E_G[level:])
                                starry_game_q += sum(E_ST[level:])
                                shiny_th_q += sum(E_S[level:EQUIP_LIMITS_E])
                                glowy_th_q += sum(E_G[level:EQUIP_LIMITS_E])
                                starry_th_q += sum(E_ST[level:EQUIP_LIMITS_E])
                    if name == "Grand Warden":
                        for eq in equipment:
                            maxLevel = eq.get("maxLevel")
                            level = eq.get("level")
                            if maxLevel == 18:
                                shiny_game_w += sum(C_S[level:])
                                glowy_game_w += sum(C_G[level:])
                                shiny_th_w += sum(C_S[level:EQUIP_LIMITS_C])
                                glowy_th_w += sum(C_G[level:EQUIP_LIMITS_C])
                            if maxLevel == 27:
                                shiny_game_w += sum(E_S[level:])
                                glowy_game_w += sum(E_G[level:])
                                starry_game_w += sum(E_ST[level:])
                                shiny_th_w += sum(E_S[level:EQUIP_LIMITS_E])
                                glowy_th_w += sum(E_G[level:EQUIP_LIMITS_E])
                                starry_th_w += sum(E_ST[level:EQUIP_LIMITS_E])
                    if name == "Royal Champion":
                        for eq in equipment:
                            maxLevel = eq.get("maxLevel")
                            level = eq.get("level")
                            if maxLevel == 18:
                                shiny_game_c += sum(C_S[level:])
                                glowy_game_c += sum(C_G[level:])
                                shiny_th_c += sum(C_S[level:EQUIP_LIMITS_C])
                                glowy_th_c += sum(C_G[level:EQUIP_LIMITS_C])
                            if maxLevel == 27:
                                shiny_game_c += sum(E_S[level:])
                                glowy_game_c += sum(E_G[level:])
                                starry_game_c += sum(E_ST[level:])
                                shiny_th_c += sum(E_S[level:EQUIP_LIMITS_E])
                                glowy_th_c += sum(E_G[level:EQUIP_LIMITS_E])
                                starry_th_c += sum(E_ST[level:EQUIP_LIMITS_E])
                    if name == "Minion Prince":
                        for eq in equipment:
                            maxLevel = eq.get("maxLevel")
                            level = eq.get("level")
                            if maxLevel == 18:
                                shiny_game_m += sum(C_S[level:])
                                glowy_game_m += sum(C_G[level:])
                                shiny_th_m += sum(C_S[level:EQUIP_LIMITS_C])
                                glowy_th_m += sum(C_G[level:EQUIP_LIMITS_C])
                            if maxLevel == 27:
                                shiny_game_m += sum(E_S[level:])
                                glowy_game_m += sum(E_G[level:])
                                starry_game_m += sum(E_ST[level:])
                                shiny_th_m += sum(E_S[level:EQUIP_LIMITS_E])
                                glowy_th_m += sum(E_G[level:EQUIP_LIMITS_E])
                                starry_th_m += sum(E_ST[level:EQUIP_LIMITS_E])

                

                epic_equ = 0
                common_equ = 0
                epic_equ_number = 0
                common_equ_number = 0
                for h in home_heroes:
                    equipment = h.get("equipment", [])
                    for item in equipment:
                        level = item.get("level", 0)
                        avg_level = item.get("maxLevel", 0)
                        if avg_level == 27:
                            epic_equ += level
                            epic_equ_number += 1
                        elif avg_level == 18:
                            common_equ += level
                            common_equ_number += 1
                if epic_equ_number == 0:
                    avg_epic = "Не відкрито ні одного епічного спорядження"
                elif epic_equ_number != 0:
                    avg_epic = (round(epic_equ / epic_equ_number, 1))
                avg_common = (round(common_equ / common_equ_number, 1))
                

                #$$$
                time_k = [2, 4, 8, 10, 12, 14, 16, 18, 20, 22, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 48, 48, 48, 48, 54, 54, 54, 54, 54, 60, 60, 60, 60, 60, 72, 72, 72, 72, 72, 72, 72, 72, 72, 72, 84, 84, 84, 84, 84, 84, 84, 84, 84, 84, 96, 96, 96, 96, 96, 96, 96, 96, 96, 96, 108, 108, 108, 108, 108, 120, 120, 120, 120, 120, 144, 144, 144, 144, 144, 144, 168, 168, 168, 168, 180, 180, 180, 180, 180, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192]
                time_q = [2, 4, 8, 10, 12, 14, 16, 18, 20, 22, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 48, 48, 48, 48, 54, 54, 54, 54, 54, 60, 60, 60, 60, 60, 72, 72, 72, 72, 72, 72, 72, 72, 72, 72, 84, 84, 84, 84, 84, 84, 84, 84, 84, 84, 96, 96, 96, 96, 96, 96, 96, 96, 96, 96, 108, 108, 108, 108, 108, 120, 120, 120, 120, 120, 144, 144, 144, 144, 144, 144, 168, 168, 168, 168, 180, 180, 180, 180, 180, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192]
                time_w = [2, 4, 8, 10, 12, 14, 16, 18, 20, 22, 24, 24, 24, 24, 24, 24, 24, 24, 24, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 48, 48, 48, 48, 48, 54, 54, 54, 54, 54, 72, 72, 72, 72, 72, 96, 96, 96, 96, 96, 108, 108, 108, 108, 108, 120, 120, 120, 120, 120, 144, 144, 144, 144, 144, 168, 168, 168, 168, 168, 180, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192]
                time_m = [2, 4, 8, 10, 12, 14, 16, 18, 20, 22, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 36, 36, 36, 36, 36, 48, 48, 48, 48, 48, 54, 54, 54, 54, 54, 72, 72, 72, 72, 72, 96, 96, 96, 96, 96, 108, 108, 108, 108, 108, 120, 120, 120, 120, 120, 144, 144, 144, 144, 144, 168, 168, 168, 168, 168, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192]
                time_c = [4, 10, 12, 20, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 36, 36, 36, 36, 36, 48, 48, 48, 48, 48, 72, 72, 72, 72, 72, 96, 96, 96, 96, 96, 120, 120, 120, 120, 120, 120, 144, 156, 168, 180, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192]

                prise_k = [5000, 5500, 6000, 6500, 7000, 7500, 8000, 8500, 10000, 10500, 11000, 11500, 12000, 12500, 13000, 13500, 14000, 14500, 15000, 17000, 19000, 21000, 23000, 25000, 27000, 29000, 31000, 33000, 35000, 37000, 39000, 41000, 43000, 45000, 47000, 49000, 51000, 53000, 55000, 58000, 61000, 64000, 67000, 70000, 73000, 76000, 79000, 82000, 85000, 86000, 87000, 88000, 89000, 90000, 93000, 96000, 99000, 102000, 105000, 107000, 109000, 111000, 113000, 115000, 117000, 119000, 121000, 123000, 125000, 130000, 135000, 140000, 145000, 150000, 155000, 160000, 165000, 170000, 175000, 180000, 19000, 200000, 210000, 220000, 230000, 240000, 250000, 260000, 270000, 280000, 290000, 300000, 310000, 320000, 340000, 350000, 360000, 370000, 380000, 400000, 410000, 420000, 430000, 450000]
                prise_q = [5000, 5500, 6000, 6500, 7000, 7500, 8000, 8500, 10000, 10500, 11000, 11500, 12000, 12500, 13000, 13500, 14000, 14500, 15000, 17000, 19000, 21000, 23000, 25000, 27000, 29000, 31000, 33000, 35000, 37000, 39000, 41000, 43000, 45000, 47000, 49000, 51000, 53000, 55000, 58000, 61000, 64000, 67000, 70000, 73000, 76000, 79000, 82000, 85000, 86000, 87000, 88000, 89000, 90000, 93000, 96000, 99000, 102000, 105000, 107000, 109000, 111000, 113000, 115000, 117000, 119000, 121000, 123000, 125000, 130000, 135000, 140000, 145000, 150000, 155000, 160000, 165000, 170000, 175000, 180000, 190000, 200000, 210000, 220000, 230000, 240000, 250000, 260000, 270000, 280000, 290000, 300000, 310000, 320000, 340000, 350000, 360000, 370000, 380000, 400000, 410000, 420000, 430000, 450000]
                prise_w = [1000000, 1000000, 1100000, 1200000, 1400000, 1500000, 1700000, 1800000, 2000000, 2300000, 2700000, 3000000, 3400000, 3700000, 4100000, 4400000, 4800000, 5100000, 5500000, 6000000, 6500000, 6600000, 6700000, 6800000, 6900000, 6600000, 6700000, 6800000, 6900000, 7000000, 7100000, 7200000, 7300000, 7400000, 7500000, 7600000, 7700000, 7800000, 7900000, 8000000, 8300000, 8600000, 8900000, 9200000, 9500000, 9800000, 10100000, 10400000, 10700000, 11000000, 11400000, 11800000, 12200000, 12600000, 13000000, 13400000, 13800000, 14200000, 14600000, 15000000, 15500000, 16000000, 16500000, 17000000, 17500000, 18000000, 18500000, 19000000, 19500000, 20000000, 20500000, 21000000, 21500000, 22000000, 22500000, 24000000, 25500000, 27000000, 28500000, 30000000]
                prise_m = [5000, 5500, 6000, 6500, 7000, 7500, 8000, 8500, 10000, 10500, 11000, 11500, 12000, 12500, 13000, 13500, 14000, 14500, 15000, 17000, 19000, 21000, 23000, 25000, 27000, 29000, 31000, 33000, 35000, 36000, 37000, 38000, 39000, 40000, 41000, 42000, 43000, 44000, 45000, 50000, 55000, 60000, 65000, 70000, 75000, 80000, 85000, 90000, 95000, 100000, 105000, 110000, 115000, 120000, 125000, 130000, 135000, 140000, 145000, 150000, 155000, 160000, 165000, 170000, 175000, 180000, 185000, 190000, 195000, 200000, 205000, 210000, 215000, 230000, 240000, 250000, 260000, 270000, 280000, 290000, 300000, 310000, 320000, 330000, 340000, 350000, 360000, 370000, 380000, 400000, 410000, 420000, 430000, 450000]
                prise_c = [10000, 15000, 20000, 25000, 30000, 35000, 40000, 45000, 50000, 53000, 56000, 59000, 62000, 65000, 70000, 75000, 80000, 85000, 90000, 95000, 100000, 105000, 110000, 115000, 120000, 125000, 130000, 135000, 140000, 145000, 150000, 155000, 160000, 165000, 170000, 175000, 180000, 200000, 220000, 240000, 260000, 280000, 300000, 320000, 340000, 350000, 360000, 370000, 380000, 400000, 410000, 420000, 430000, 450000]

                game_time_veriable_k = sum(time_k[level_king:level_king_max])
                game_time_veriable_q = sum(time_q[level_queen:level_queen_max])
                game_time_veriable_w = sum(time_w[level_warden:level_warden_max])
                game_time_veriable_m = sum(time_m[level_minion:level_minion_max])
                game_time_veriable_c = sum(time_c[level_champion:level_champion_max])

                game_prise_veriable_k = sum(prise_k[level_king:level_king_max])
                game_prise_veriable_q = sum(prise_q[level_queen:level_queen_max])
                game_prise_veriable_w = sum(prise_w[level_warden:level_warden_max])
                game_prise_veriable_m = sum(prise_m[level_minion:level_minion_max])
                game_prise_veriable_c = sum(prise_c[level_champion:level_champion_max])


                th_time_veriable_k = sum(time_k[level_king:th_max_king])
                th_time_veriable_q = sum(time_q[level_queen:th_max_queen])
                th_time_veriable_w = sum(time_w[level_warden:th_max_warden])
                th_time_veriable_m = sum(time_m[level_minion:th_max_minion])
                th_time_veriable_c = sum(time_c[level_champion:th_max_champion])

                th_prise_veriable_k = sum(prise_k[level_king:th_max_king])
                th_prise_veriable_q = sum(prise_q[level_queen:th_max_queen])
                th_prise_veriable_w = sum(prise_w[level_warden:th_max_warden])
                th_prise_veriable_m = sum(prise_m[level_minion:th_max_minion])
                th_prise_veriable_c = sum(prise_c[level_champion:th_max_champion])





                #тх2
                builderHallLevel = data.get("builderHallLevel")
                builderBaseTrophies = data.get("builderBaseTrophies")


                bestBuilderBaseTrophies = data.get("bestBuilderBaseTrophies")
                builderBaseLeague = data.get("builderBaseLeague").get("name")


                message_parts = []
                # message_parts.append()
                message_parts.append(f"◻️*ЗАГАЛЬНА ІНФОРМАЦІЯ*◻️\n▪️{name_player} / {taaag}\n▫️Клан: {clanName} / {clanTag}. {clanLevel} рівень\n▪️Рівень TH: {townHallLevel}\n▫️Рівень акаунту: {expLevel}\n▪️Ліга: {league_tier}\n▫️Минулий рекорд: {past_record}\n▪️Вкрадено гоблінських зірок: {goblins_star}\n▫️Виграно матчів: {win_game}\n▪️Добуто кристалів з перешкод: {round(total_gems, 0)}\n▫️Досягнень рівня 3: {a_3_stars}\n▪️Досягнень рівня 2: {a_2_stars}\n▫️Досягнень рівня 1: {a_1_stars}\n▪️Досягнень рівня 0: {a_0_stars}\n▫️Кількість максимальних юнітів та заклинань: {troops_max}\n")
                if level_king > 0:
                    message_parts.append(f"◻️*Barbarian King*\n▪️{level_king} lvl / {level_king_max} lvl\n▫️Доступно для  TH *{townHallLevel}*: {th_max_king} lvl\n▪️Недостатньо до {th_max_king} lvl: {rem_king} lvl\n▫️До {th_max_king} lvl потрібно: {f'{th_prise_veriable_k:,}'.replace(",", " ")} чорного еліксиру та {round(th_time_veriable_k / 24, 1)} днів({th_time_veriable_k} годин)\n▪️Недостатньо до {level_king_max} lvl: {max_rem_king} lvl\n▫️До {level_king_max}(MAX) lvl потрібно: {f'{game_prise_veriable_k:,}'.replace(",", " ")} чорного еліксиру та {round(game_time_veriable_k / 24, 1)} днів({th_time_veriable_k} годин)\n▪️Прокачано {perc_th_king}% на TH {townHallLevel}\nПрокачано {perc_full_king}% від full lvl героя\n\n◻️*СПОРЯДЖЕННЯ*\n▪️Недостатньо до full lvl доступного на TH {townHallLevel}: {shiny_th_k} блискучої руди, {glowy_th_k} сяючої руди, {starry_th_k} зіркової руди\n▫️Недостатньо до full lvl задіяного спорядження: {shiny_game_k} блискучої руди, {glowy_game_k} сяючої руди, {starry_game_k} зіркової руди\n")
                if level_queen > 0:
                    message_parts.append(f"◻️*Archer Queen*\n▪️{level_queen} lvl / {level_queen_max} lvl\n▫️Доступно для  TH {townHallLevel}: {th_max_queen} lvl\n▪️Недостатньо до {th_max_queen} lvl: {rem_queen} lvl\n▫️До {th_max_queen} lvl потрібно: {f'{th_prise_veriable_q:,}'.replace(",", " ")} чорного еліксиру та {round(th_time_veriable_q / 24, 1)} днів({th_time_veriable_q} годин)\n▪️Недостатньо до {level_queen_max} lvl: {max_rem_queen} lvl\n▫️До {level_queen_max}(MAX) lvl потрібно: {f'{game_prise_veriable_q:,}'.replace(",", " ")} чорного еліксиру та {round(game_time_veriable_q / 24, 1)} днів({th_time_veriable_q} годин)\n▪️Прокачано {perc_th_queen}% на TH {townHallLevel}\nПрокачано {perc_full_queen}% від full lvl героя\n\n◻️*СПОРЯДЖЕННЯ*\n▪️Недостатньо до full lvl доступного на TH {townHallLevel}: {shiny_th_q} блискучої руди, {glowy_th_q} сяючої руди, {starry_th_q} зіркової руди\n▫️Недостатньо до full lvl задіяного спорядження: {shiny_game_q} блискучої руди, {glowy_game_q} сяючої руди, {starry_game_q} зіркової руди\n")
                if level_warden > 0:
                    message_parts.append(f"◻️*Grand Warden*\n▪️{level_warden} lvl / {level_warden_max} lvl\n▫️Доступно для  TH {townHallLevel}: {th_max_warden} lvl\n▪️Недостатньо до {th_max_warden} lvl: {rem_warden} lvl\n▫️До {th_max_warden} lvl потрібно: {f'{th_prise_veriable_w:,}'.replace(",", " ")} еліксиру та {round(th_time_veriable_w / 24, 1)} днів({th_time_veriable_w} годин)\n▪️Недостатньо до {level_warden_max} lvl: {max_rem_warden} lvl\n▫️До {level_warden_max}(MAX) lvl потрібно: {f'{game_prise_veriable_w:,}'.replace(",", " ")} еліксиру та {round(game_time_veriable_w / 24, 1)} днів({th_time_veriable_w} годин)\n▪️Прокачано {perc_th_warden}% на TH {townHallLevel}\nПрокачано {perc_full_warden}% від full lvl героя\n\n◻️*СПОРЯДЖЕННЯ*\n▪️Недостатньо до full lvl доступного на TH {townHallLevel}: {shiny_th_w} блискучої руди, {glowy_th_w} сяючої руди, {starry_th_w} зіркової руди\n▫️Недостатньо до full lvl задіяного спорядження: {shiny_game_w} блискучої руди, {glowy_game_w} сяючої руди, {starry_game_w} зіркової руди\n")
                if level_minion > 0:
                    message_parts.append(f"◻️*Minion Prince*\n▪️{level_minion} lvl / {level_minion_max} lvl\n▫️Доступно для  TH {townHallLevel}: {th_max_minion} lvl\n▪️Недостатньо до {th_max_minion} lvl: {rem_minion} lvl\n▫️До {th_max_minion} lvl потрібно: {f'{th_prise_veriable_m:,}'.replace(",", " ")} чорного еліксиру та {round(th_time_veriable_m / 24, 1)} днів({th_time_veriable_m} годин)\n▪️Недостатньо до {level_minion_max} lvl: {max_rem_minion} lvl\n▫️До {level_minion_max}(MAX) lvl потрібно: {f'{game_prise_veriable_m:,}'.replace(",", " ")} чорного еліксиру та {round(game_time_veriable_m / 24, 1)} днів({th_time_veriable_m} годин)\n▪️Прокачано {perc_th_minion}% на TH {townHallLevel}\nПрокачано {perc_full_minion}% від full lvl героя\n\n◻️*СПОРЯДЖЕННЯ*\n▪️Недостатньо до full lvl доступного на TH {townHallLevel}: {shiny_th_m} блискучої руди, {glowy_th_m} сяючої руди, {starry_th_m} зіркової руди\n▫️Недостатньо до full lvl задіяного спорядження: {shiny_game_m} блискучої руди, {glowy_game_m} сяючої руди, {starry_game_m} зіркової руди\n")
                if level_champion > 0:
                    message_parts.append(f"◻️*Royal Champion*\n▪️{level_champion} lvl / {level_champion_max} lvl\n▫️Доступно для  TH {townHallLevel}: {th_max_champion} lvl\n▪️Недостатньо до {th_max_champion} lvl: {rem_champion} lvl\n▫️До {th_max_champion} lvl потрібно: {f'{th_prise_veriable_c:,}'.replace(",", " ")} чорного еліксиру та {round(th_time_veriable_c / 24, 1)} днів({th_time_veriable_c} годин)\n▪️Недостатньо до {level_champion_max} lvl: {max_rem_champion} lvl\n▫️До {level_champion_max}(MAX) lvl потрібно: {f'{game_prise_veriable_c:,}'.replace(",", " ")} чорного еліксиру та {round(game_time_veriable_c / 24, 1)} днів({th_time_veriable_c} годин)\n▪️Прокачано {perc_th_champion}% на TH {townHallLevel}\nПрокачано {perc_full_champion}% від full lvl героя\n\n◻️*СПОРЯДЖЕННЯ*\n▪️Недостатньо до full lvl доступного на TH {townHallLevel}: {shiny_th_c} блискучої руди, {glowy_th_c} сяючої руди, {starry_th_c} зіркової руди\n▫️Недостатньо до full lvl задіяного спорядження: {shiny_game_c} блискучої руди, {glowy_game_c} сяючої руди, {starry_game_c} зіркової руди\n")
                final_text = "\n\n".join(message_parts)
                # await message.answer(f"{name_player} / {taaag}\nКлан: {clanName} / {clanTag}. {clanLevel} рівень\nРівень ліги: {league_tier}\nМинулий рекорд: {past_record}\nВкрадено гоблінських зірок: {goblins_star}\nВиграно матчів: {win_game}\nДобуто кристалів з перешкод: {total_gems}\nДосягнень рівня 3: {a_3_stars}\nДосягнень рівня 2: {a_2_stars}\nДосягнень рівня 1: {a_1_stars}\nДосягнень рівня 0: {a_0_stars}\nМАКС рівень а лабораторії: {troops_max}\n")
                await message.answer(final_text, parse_mode="Markdown")





async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())