import google.generativeai as genai
import telegram
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters

# تنظیمات
GOOGLE_API_KEY = ""  # کلید API شما
TELEGRAM_BOT_TOKEN = ":-" # توکن ربات تلگرام شما

# پیکربندی Gemini
genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-pro')

# پیکربندی ربات تلگرام
application = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

# تعریف handler ها
async def start(update, context):  # اضافه شدن async
    """پیام خوش‌آمدگویی و راهنمایی"""
    await context.bot.send_message(chat_id=update.effective_chat.id, text="سلام! من ربات مجهز به Gemini هستم. می‌تونید با من صحبت کنید و من به سوالات شما پاسخ می‌دم.") # اضافه شدن await

async def handle_message(update, context):  # اضافه شدن async
    """پردازش پیام کاربر و ارسال پاسخ Gemini"""
    user_message = update.message.text
    try:
        response = model.generate_content(user_message)
        await context.bot.send_message(chat_id=update.effective_chat.id, text=response.text) # اضافه شدن await
    except Exception as e:
        print(f"Error: {e}")
        await context.bot.send_message(chat_id=update.effective_chat.id, text="متاسفم، مشکلی پیش اومد. لطفا دوباره امتحان کنید.") # اضافه شدن await

# اضافه کردن handler ها
start_handler = CommandHandler('start', start)
message_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message)

application.add_handler(start_handler)
application.add_handler(message_handler)

# شروع ربات
application.run_polling()