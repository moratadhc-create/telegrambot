from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import nest_asyncio
import asyncio

TOKEN = "8384410021:AAGH2UfDfTW9F9-HCK1Rwaz6ostQOakGnlo"
ADMIN_ID = 8231107986

nest_asyncio.apply()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Bonjour ! Je suis ton bot Telegram. Envoie-moi un message et je le transmettrai à l’administrateur."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    text = update.message.text

    admin_message = f"📨 Nouveau message de @{user.username or user.first_name} (ID: {user.id}) :\n\n{text}"

    await context.bot.send_message(chat_id=ADMIN_ID, text=admin_message)

    await update.message.reply_text("✅ Ton message a bien été transmis à l’administrateur.")

async def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Bot en cours d’exécution...")
    await app.run_polling()

if __name__ == "__main__":
    asyncio.run(main())
