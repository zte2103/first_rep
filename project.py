import telebot, PIL
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, KeyboardButton

bot = telebot.TeleBot('8863155185:AAHoH3pzzBJ3rM3COdss4qdrRrTT1oy6AUw')

@bot.message_handler(commands=['start'])
def start(message):
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    
    but1 = KeyboardButton(text='🏆Чемпионы')
    but2 = KeyboardButton(text='🌍ЧМ')
    keyboard.add(but1, but2)
    
    bot.send_message(
        message.chat.id, 
        'Привет! Я футбольный бот-аналитик.\n\n'
        'Я могу разобрать все европейские топ-клубы, которые выиграли свои чемпионаты в этом сезоне🏆\n\n'
        'А также могу рассказать про предстоящий Чемпионат Мира🌍',
        reply_markup=keyboard
    )

@bot.message_handler(func=lambda message: message.text == '🏆Чемпионы')
def clubs(message):
    keyboard = InlineKeyboardMarkup()
    
    but3 = InlineKeyboardButton(text='🔵Зенит🔵', callback_data='but3')
    but4 = InlineKeyboardButton(text='🔴Бавария🔴', callback_data='but4')
    but5 = InlineKeyboardButton(text='🔴Арсенал⚪', callback_data='but5')
    but6 = InlineKeyboardButton(text='🔵Интер⚫', callback_data='but6')
    but7 = InlineKeyboardButton(text='🔵ПСЖ🔴', callback_data='but7')
    but8 = InlineKeyboardButton(text='🔵Барселона🔴', callback_data='but8')
    keyboard.add(but3, but4)
    keyboard.add(but5, but6)
    keyboard.add(but7, but8)
    
    bot.send_message(
        message.chat.id,
        'Какой клуб мне проанализировать?',
        reply_markup=keyboard
    )

@bot.message_handler(func=lambda message: message.text == '🌍ЧМ')
def wc(message):
    bot.send_message(
        message.chat.id,
        'Чемпионат Мира 2026 будет проводиться в США, Канаде и Мексике с 11 июня по 19 июля!\n'
        'Впервые в истории в нём будут принимать участие 48 команд. Всего будет проведено 104 матча.\n'
        'Главные фавориты: Испания, Франция, Аргентина и Португалия.\n\n'
        'Прошлый Чемпионат Мира:\n\n'
        '🥇Аргентина\n'
        '🥈Франция\n'
        '🥉Хорватия\n\n'
        '🔝Лучший игрок: Лионель Месси\n'
        '🔝Лучший молодой игрок: Энцо Фернандес\n'
        '🔝Лучший бомбардир: Килиан Мбаппе - 8 голов\n'
        '🔝Лучший вратарь: Эмилиано Мартинес'
    )

@bot.callback_query_handler(func=lambda call: call.data == 'but3')
def zenit(call):
    keyboard = InlineKeyboardMarkup()
    back_but = InlineKeyboardButton(text='Назад', callback_data='back_clubs')
    keyboard.add(back_but)

    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text='РПЛ. Итоги сезона 2025/26:\n\n'
             '🥇Зенит - 68 оч.\n'
             '🥈Краснодар - 66 оч.\n'
             '🥉Локомотив - 53 оч.\n\n'
             'Зенит в 11-й раз стал чемпионом и опередил Спартак (10). Сергей Семак взял 7-ое чемпионство в тренерской карьере.\n\n'
             'Статистика матчей в лиге:\n🟢20 побед\n🟡8 ничьих\n🔴2 поражения\n\n'
             '⚽Голы в лиге: 53 забили - 19 пропустили (лучшая оборона в лиге)\n'
             '🔝Лучший бомбардир: Александр Соболев - 10 голов в РПЛ\n'
             '🔝Лучший ассистент: Максим Глушенков - 8 ассистов в РПЛ\n\n'
             '❌Полуфинал Пути РПЛ\n\n'
             '🌟Общая моя оценка: 6 из 10',
        reply_markup=keyboard
    )

@bot.callback_query_handler(func=lambda call: call.data == 'but4')
def bavaria(call):
    keyboard = InlineKeyboardMarkup()
    back_but = InlineKeyboardButton(text='Назад', callback_data='back_clubs')
    keyboard.add(back_but)
    
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text='Бундеслига. Итоги сезона 2025/26:\n\n'
             '🥇Бавария – 89 оч.\n'
             '🥈Боруссия Д – 73 оч.\n'
             '🥉РБ Лейпциг – 65 оч.\n\n'
             'Это рекордный 35-ый титул в истории Баварии и второй подряд для Венсана Компани.\n\n'
             'Статистика матчей в лиге:\n🟢28 побед\n🟡5 ничьих\n🔴1 поражение\n\n'
             '⚽Голы в лиге: 122 забили (рекорд) - 36 пропустили\n'
             '🔝Лучший бомбардир: Харри Кейн - 61 гол (36 в лиге).\n'
             '🔝Лучший ассистент: Майкл Олисе - 27 ассистов (19 в лиге)\n\n'
             '🏆Кубок Германии\n❌Полуфинал ЛЧ\n\n'
             '🌟Общая моя оценка: 9.5 из 10',
        reply_markup=keyboard
    )

@bot.callback_query_handler(func=lambda call: call.data == 'but5')
def arsenal(call):
    keyboard = InlineKeyboardMarkup()
    back_but = InlineKeyboardButton(text='Назад', callback_data='back_clubs')
    keyboard.add(back_but)
    
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text='АПЛ. Итоги сезона 2025/26:\n\n'
             '🥇Арсенал – 85 оч.\n'
             '🥈Ман Сити – 78 оч.\n'
             '🥉Ман Юнайтед – 71 оч.\n\n'
             'Впервые за 22 года канониры выиграли АПЛ. Этот титул стал 14-ым в истории Арсенала.\n\n'
             'Статистика матчей в лиге:\n🟢26 побед\n🟡7 ничьих\n🔴5 поражений\n\n'
             '⚽Голы в лиге: 71 забили - 27 пропустили\n'
             '🔝Лучший бомбардир: Виктор Дьёкереш - 21 гол (14 в лиге)\n'
             '🔝Лучший ассистент: Леонардо Троссард - 10 ассистов (6 в лиге)\n\n'
             '❌Финал ЛЧ\n❌1/4 Кубка Англии\n❌Финал Кубка Лиги\n\n'
             '🌟Общая моя оценка: 8.5 из 10',
        reply_markup=keyboard
    )

@bot.callback_query_handler(func=lambda call: call.data == 'but6')
def inter(call):
    keyboard = InlineKeyboardMarkup()
    back_but = InlineKeyboardButton(text='Назад', callback_data='back_clubs')
    keyboard.add(back_but)
    
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text='Серия А. Итоги сезона 2025/26:\n\n'
             '🥇Интер – 87 оч.\n'
             '🥈Наполи – 76 оч.\n'
             '🥉Рома – 73 оч.\n\n'
             'Это 21-ый титул в истории Интера (больше только у Ювентуса - 36).\n\n'
             'Статистика матчей в лиге:\n🟢27 побед\n🟡6 ничьих\n🔴5 поражений\n\n'
             '⚽Голы в лиге: 89 забили - 35 пропустили\n'
             '🔝Лучший бомбардир: Лаотаро Мартинез - 22 гола (17 в лиге)\n'
             '🔝Лучший ассистент: Федерико Димарко - 17 ассистов (17 в лиге)\n\n'
             '🏆Кубок Италии\n❌Полуфинал Суперкубка Италии\n❌1/16 финала ЛЧ\n\n'
             '🌟Общая моя оценка: 8 из 10',
        reply_markup=keyboard
    )

@bot.callback_query_handler(func=lambda call: call.data == 'but7')
def psg(call):
    keyboard = InlineKeyboardMarkup()
    back_but = InlineKeyboardButton(text='Назад', callback_data='back_clubs')
    keyboard.add(back_but)
    
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text='Лига 1. Итоги сезона 2025/26:\n\n'
             '🥇ПСЖ – 76 оч.\n'
             '🥈Ланс – 70 оч.\n'
             '🥉Лилль – 61 оч.\n\n'
             'ПСЖ в 5-ый раз подряд и в рекордный 14-ый раз в истории становится чемпионом Франции.\n\n'
             'Статистика матчей в лиге:\n🟢24 победы\n🟡4 ничьи\n🔴6 поражений\n\n'
             '⚽Голы в лиге: 74 забили - 29 пропустили\n'
             '🔝Лучший бомбардир: Усман Дембеле - 20 голов (10 в лиге)\n'
             '🔝Лучший ассистент: Усман Дембеле - 11 ассистов (7 в лиге)\n\n'
             '🏆Лига Чемпионов\n🏆Суперкубок УЕФА\n❌1/16 Кубка Франции\n'
             'ПСЖ - вторая команда в истории, защитившая титул Лиги Чемпионов (первая - Реал Мадрид в 2017 году)\n\n'
             '🌟Общая моя оценка: 9.5 из 10',
        reply_markup=keyboard
    )
    
@bot.callback_query_handler(func=lambda call: call.data == 'but8')
def barcelona(call):
    keyboard = InlineKeyboardMarkup()
    back_but = InlineKeyboardButton(text='Назад', callback_data='back_clubs')
    keyboard.add(back_but)
    
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text='Ла Лига. Итоги сезона 2025/26:\n\n'
             '🥇Барселона – 94 оч.\n'
             '🥈Реал М – 86 оч.\n'
             '🥉Вильярреал – 72 оч.\n\n'
             'Барселона 13-ый раз выиграла чемпионат в XXI веке (больше только в топ-лигах у Баварии - 19). Этот титул стал вторым подряд для Ханси Флика.\n\n'
             'Статистика матчей в лиге:\n🟢31 победа\n🟡1 ничья\n🔴6 поражений\n\n'
             '⚽Голы в лиге: 95 забили - 36 пропустили\n'
             '🔝Лучший бомбардир: Ламин Ямаль - 24 гола (16 в лиге)\n'
             '🔝Лучший ассистент: Ламин Ямаль - 17 ассистов (11 в лиге)\n\n'
             '🏆Суперкубок Испании\n❌Полуфинал Кубка Испании\n❌1/4 финала ЛЧ\n\n'
             '🌟Общая моя оценка: 8.5 из 10',
        reply_markup=keyboard
    )

@bot.callback_query_handler(func=lambda call: call.data == 'back_clubs')
def back_clubs(call):
    keyboard = InlineKeyboardMarkup()
    
    but3 = InlineKeyboardButton(text='🔵Зенит🔵', callback_data='but3')
    but4 = InlineKeyboardButton(text='🔴Бавария🔴', callback_data='but4')
    but5 = InlineKeyboardButton(text='🔴Арсенал⚪', callback_data='but5')
    but6 = InlineKeyboardButton(text='🔵Интер⚫', callback_data='but6')
    but7 = InlineKeyboardButton(text='🔵ПСЖ🔴', callback_data='but7')
    but8 = InlineKeyboardButton(text='🔵Барселона🔴', callback_data='but8')
    
    keyboard.add(but3, but4)
    keyboard.add(but5, but6)
    keyboard.add(but7, but8)
    
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text='Какой клуб мне проанализировать?',
        reply_markup=keyboard
    )

print('Бот запущен...')
bot.polling(none_stop=True)