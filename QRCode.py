import telebot
import segno
from io import BytesIO



token = "8537548200:AAG8DCmDl-8LG4JhkqpWx5CVhj1VxiePzys"
FlashBytesTeam = telebot.TeleBot(token)



@FlashBytesTeam.message_handler(commands=["start"])
def s(m):
    name = m.from_user.first_name
    FlashBytesTeam.reply_to(m, f"اهلا عزيزي {name} أرسل نص او رابط وساقوم بتحويله الى رمز QRCode")



@FlashBytesTeam.message_handler(func=lambda m: True)
def s1(m):
    data = m.text
    qr = segno.make(data)
    bio = BytesIO()
    qr.save(bio, kind="png", scale=10)
    bio.seek(0)
    FlashBytesTeam.send_photo(m.chat.id, bio)
    
    
    

FlashBytesTeam.polling()
