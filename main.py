import telebot
from telebot import types
from logic import manager
from config import token
bot = telebot.TeleBot(token)

AVAILABLE_GROUPS = ["Пайтон", "Пайтон Про", "Пайтон лвл 3", "Юнити", "Графический дизайн","Все курсы","Сегодня"]

def get_groups_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton("Пайтон")
    btn2 = types.KeyboardButton("Пайтон Про")
    btn3 = types.KeyboardButton("Пайтон лвл 3")
    btn4 = types.KeyboardButton("Юнити")
    btn5 = types.KeyboardButton("Графический дизайн")
    btn6 = types.KeyboardButton('Все курсы')
    btn7 = types.KeyboardButton('Сегодня')

    markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7)
    return markup

@bot.message_handler(func=lambda message: message.text == 'Сегодня')
def send_today_schedule(message):
    from datetime import datetime
    days_translation = {
        "Monday": "Понедельник",
        "Tuesday": "Вторник",
        "Wednesday": "Среда",
        "Thursday": "Четверг",
        "Friday": "Пятница",
        "Saturday": "Суббота",
        "Sunday": "Воскресенье"
    }
    eng_day = datetime.now().strftime("%A")
    today = days_translation.get(eng_day, eng_day)
    today_schedule = manager.get_today_schedule(today) 
    
    if today_schedule:
        response = f"Расписание на сегодня ({today}):\n\n"
        for course, group, time in today_schedule:
            response += f"Курс: {course}\nГруппа: {group}\nВремя: {time}\n\n"
    else:
        response = f"На сегодня ({today}) расписание не найдено."
    
    bot.send_message(message.chat.id, response)

@bot.message_handler(func=lambda message: message.text == 'Сегодня')
def send_today_schedule(message):
    from datetime import datetime
    today = datetime.now().strftime("%A")
    today_schedule = manager.get_today_schedule(today)
    if today_schedule:
        response = f"Расписание на сегодня ({today}):\n\n"
        for course, group, time in today_schedule:
            response += f"Курс: {course}\nГруппа: {group}\nВремя: {time}\n\n"
    else:
        response = f"На сегодня ({today}) расписание не найдено."
    
    bot.send_message(message.chat.id, response)

@bot.message_handler(func=lambda message: message.text in AVAILABLE_GROUPS)
def send_schedule(message):
    course_name = message.text
    if course_name == 'Все курсы':
        schedule = manager.get_all_school_schedule()
        response = "Расписание всех курсов:\n\n"
        for course, group, time, day in schedule:
            response += f"Курс: {course}\nГруппа: {group}\nВремя: {time}\nДень: {day}\n\n"
    else:
        schedule = manager.get_schedule(course_name)
        if schedule:
            response = f"Расписание для курса {course_name}:\n\n"
            for group, time, day in schedule:
                response += f"Группа: {group}\nВремя: {time}\nДень: {day}\n\n"
        else:
            response = f"Расписание для курса {course_name} не найдено."
    
    bot.send_message(message.chat.id, response)

@bot.message_handler(content_types=['text'])
def send_unknown(message):
    bot.send_message(
        message.chat.id, 
        "Пожалуйста, выберите курс из предложенных вариантов.", 
        reply_markup=get_groups_keyboard()
    )

if __name__ == "__main__":
    print("Бот успешно запущен!")


bot.infinity_polling()