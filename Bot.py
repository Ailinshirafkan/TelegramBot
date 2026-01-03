from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes  

async def start (update: Update, cotext: ContextTypes.DEFAULT_TYPE ):
    await update.message.reply_text("Hi")

