import os
import random
import threading
import logging

from flask import Flask
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")
GROUP_ID = os.getenv("GROUP_ID")

web = Flask(__name__)

balances = {}
questions = [
    ("Какая столица Франции?", "париж"),
    ("Сколько будет 12 × 8?", "96"),
    ("Какая планета известна как Красная планета?", "марс"),
    ("Сколько дней в високосном году?", "366"),
]

@web.route("/")
def home():
    return "Alishan Earn Bot is running!"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 Добро пожаловать в Alishan Earn!\n"
        "Используй /balance, /profile, /games и /leaders."
    )

async def balance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    coins = balances.get(user_id, 0)
    await update.message.reply_text(f"🪙 Твой баланс: {coins} Coins")

async def profile(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    coins = balances.get(user.id, 0)
    await update.message.reply_text(
        f"👤 {user.first_name}\n🪙 Баланс: {coins} Coins"
    )

async def games(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎮 Новые вопросы публикуются в канале каждые 5 минут."
    )

async def leaders(update: Update, context: ContextTypes.DEFAULT_TYPE):
    top = sorted(balances.items(), key=lambda x: x[1], reverse=True)[:10]
    if not top:
        await update.message.reply_text("Пока игроков нет.")
        return

    result = "🏆 ТОП ИГРОКОВ\n\n"
    for place, (user_id, coins) in enumerate(top, 1):
        result += f"{place}. Игрок {user_id}: {coins} Coins\n"

    await update.message.reply_text(result)

async def publish_game(context: ContextTypes.DEFAULT_TYPE):
    question, answer = random.choice(questions)
    context.application.bot_data["answer"] = answer
    context.application.bot_data["winner"] = None

    await context.bot.send_message(
        chat_id=CHANNEL_ID,
        text=f"🎮 ALISHAN EARN\n\n❓ {question}\n\nПиши ответ в группе!"
    )

async def check_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if str(update.effective_chat.id) != GROUP_ID:
        return

    answer = context.application.bot_data.get("answer")
    if not answer or context.application.bot_data.get("winner"):
        return

    if update.message.text.strip().lower() == answer:
        user = update.effective_user
        reward = random.randint(6, 9)
        balances[user.id] = balances.get(user.id, 0) + reward
        context.application.bot_data["winner"] = user.id

        await update.message.reply_text(
            f"🏆 Победитель: {user.first_name}!\n"
            f"🎁 Награда: {reward} Coins"
        )

def run_bot():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("balance", balance))
    app.add_handler(CommandHandler("profile", profile))
    app.add_handler(CommandHandler("games", games))
    app.add_handler(CommandHandler("leaders", leaders))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, check_answer)
    )

    app.job_queue.run_repeating(
        publish_game, interval=300, first=10
    )

    app.run_polling()

if __name__ == "__main__":
    if not TOKEN or not CHANNEL_ID or not GROUP_ID:
        raise RuntimeError("Не заданы Environment Variables")

    threading.Thread(target=run_bot, daemon=True).start()
    web.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
