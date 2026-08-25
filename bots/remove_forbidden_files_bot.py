from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, ContextTypes, filters
import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Forbidden extensions (lowercase, with leading dot)
FORBIDDEN_EXT = {'.exe', '.bat', '.cmd', '.apk', '.msi', '.scr', '.dll', '.jar', '.vbs', '.ps1'}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot is running. I will delete messages that contain forbidden file types.")

async def handle_documents(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.effective_message
    chat = update.effective_chat
    if not message or not chat:
        return

    # Only act in groups/supergroups
    if chat.type not in ("group", "supergroup"):
        return

    doc = message.document
    if not doc:
        return

    filename = (doc.file_name or "").lower()
    if not filename:
        return

    if any(filename.endswith(ext) for ext in FORBIDDEN_EXT):
        try:
            await context.bot.delete_message(chat_id=chat.id, message_id=message.message_id)
            logger.info("Deleted message %s in chat %s for file %s", message.message_id, chat.id, filename)
        except Exception as e:
            logger.error("Failed to delete message %s in chat %s: %s", message.message_id, chat.id, e)


if __name__ == '__main__':
    token = os.environ.get('TELEGRAM_TOKEN')
    if not token:
        print("Please set TELEGRAM_TOKEN environment variable or export it in your environment.")
        exit(1)

    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    # Handle documents (files sent to the chat)
    app.add_handler(MessageHandler(filters.Document.ALL, handle_documents))

    print("Bot starting (polling)...")
    app.run_polling()
