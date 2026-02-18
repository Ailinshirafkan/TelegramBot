from telegram import Update
from telegram.ext import ApplicationBuilder,CommandHandler,ContextTypes
from openai import OpenAI

TOKEN = "input token"
client = OpenAI(api_key="API_KEY")#Ailinshirafkan

async def story(update: Update, context:ContextTypes.DEFAULT_TYPE):
    prompt = "یک داستان بازی فانتزی با قهرمان تنها بساز"
    response = client.chat.completions.create(model="gpt-4o-mini",messages=[{"role": "user","content":prompt}])
    result = response.choices[0].message.content
    await update.message.reply_text(result)

async def npc(update: Update,context:ContextTypes.DEFAULT_TYPE):
    prompt = ""
    response = client.chat.completions.create(model="gpt-4o-mini",messages=[{"role": "user","content":prompt}])
    result = response.choices[0].message.content
    await update.message.reply_text(result)


async def level(update: Update,context:ContextTypes.DEFAULT_TYPE):
    prompt = ""
    response = client.chat.completions.create(model="gpt-4o-mini",messages=[{"role": "user","content":prompt}])
    result = response.choices[0].message.content
    await update.message.reply_text(result)

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("story",story))
app.add_handler(CommandHandler("npc",npc))#Ailinshirafkan
app.add_handler(CommandHandler("level",level))

app.run_polling()#Ailinshirafkan
