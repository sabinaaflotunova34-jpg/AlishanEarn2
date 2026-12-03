import os
import asyncio
import random
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")
GROUP_ID = os.getenv("GROUP_ID")

logging.basicConfig(level=logging.INFO)

balances = {}

QUESTIONS = [
    ("Какая столица Франции?", "париж"),
    ("Сколько будет 12 × 8?", "96"),
    ("Какая планета известна как Красная планета?", "марс"),
    ("Сколько дней в високосном году?", "366"),
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👑 Добро пожаловать в Alishan Earn!")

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
    await update.message.reply_text("🎮 Игры публикуются каждые 5 минут в канале!")

async def leaders(update: Update, context: ContextTypes.DEFAULT_TYPE):
    top = sorted(balances.items(), key=lambda x: x[1], reverse=True)[:10]
    if not top:
        await update.message.reply_text("Пока игроков нет.")
        return
    text = "🏆 ТОП ИГРОКОВ\n\n"
    for place, (user_id, coins) in enumerate(top, 1):
        text += f"{place}. Игрок {user_id}: {coins} Coins\n"
    await update.message.reply_text(text)

async def publish_game(context: ContextTypes.DEFAULT_TYPE):
    question, answer = random.choice(QUESTIONS)
    context.application.bot_data["answer"] = answer
    context.application.bot_data["winner"] = None

    await context.bot.send_message(
        chat_id=CHANNEL_ID,
        text=f"🎮 ALISHAN EARN — ИГРА!\n\n❓ {question}\n\nПиши ответ в комментариях!"
    )

async def check_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.id != int(GROUP_ID):
        return

    answer = context.application.bot_data.get("answer")
    if not answer or context.application.bot_data.get("winner"):
        return

    if update.message.text.strip().lower() == answer:
        user_id = update.effective_user.id
        reward = random.randint(6, 9)
        balances[user_id] = balances.get(user_id, 0) + reward
        context.application.bot_data["winner"] = user_id

        await update.message.reply_text(
            f"🏆 Победитель: {update.effective_user.first_name}!\n"
            f"🎁 Награда: {reward} Coins"
        )

async def main():
    if not TOKEN or not CHANNEL_ID or not GROUP_ID:
        raise RuntimeError("Set BOT_TOKEN, CHANNEL_ID and GROUP_ID first.")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("balance", balance))
    app.add_handler(CommandHandler("profile", profile))
    app.add_handler(CommandHandler("games", games))
    app.add_handler(CommandHandler("leaders", leaders))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_answer))

    app.job_queue.run_repeating(publish_game, interval=300, first=10)

    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
