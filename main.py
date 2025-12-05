import telebot
from telebot import types
import requests

BOT_TOKEN = 'hey ;)'

bot = telebot.TeleBot(BOT_TOKEN)

def get_cat_image():
    try:
        response = requests.get('https://api.thecatapi.com/v1/images/search')
        if response.status_code == 200:
            data = response.json()
            return data[0]['url']
    except Exception as e:
        print(f"Ошибка при получении картинки: {e}")
        return None

def get_keyboard():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(types.KeyboardButton('Кот'))
    return keyboard

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, 'Привет! Нажми на кнопку или напиши "Кот"! 🐱', reply_markup=get_keyboard())

@bot.message_handler(commands=['cat'])
def send_cat_command(message):
    cat_url = get_cat_image()
    
    if cat_url:
        bot.send_photo(message.chat.id, cat_url, caption='🐱 Мяу!')
    else:
        bot.reply_to(message, 'Не удалось загрузить картинку кота 😿')

@bot.message_handler(func=lambda message: message.text and 'кот' in message.text.lower())
def send_cat(message):
    cat_url = get_cat_image()
    
    if cat_url:
        bot.send_photo(message.chat.id, cat_url, caption='🐱 Мяу!')
    else:
        bot.reply_to(message, 'Не удалось загрузить картинку кота 😿')

if __name__ == '__main__':
    print('Бот запущен...')
    bot.polling(none_stop=True)
