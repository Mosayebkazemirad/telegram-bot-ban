import logging
import time
from telegram import Update, ChatMemberUpdated
from telegram.ext import Application, ChatMemberHandler, ContextTypes

BOT_TOKEN = "9011700269:AAFNaQ5vIAM_IaGaFb3orZAhL0X0WiwjsDI"

logging.basicConfig(level=logging.INFO)

async def on_member_update(
    update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    result: ChatMemberUpdated | None = update.chat_member
    if not result:
        return

    old_status = result.old_chat_member.status
    new_status = result.new_chat_member.status

    if old_status == "member" and new_status == "left":
        user = result.new_chat_member.user
        chat_id = result.chat.id
        try:
            await context.bot.ban_chat_member(chat_id=chat_id, user_id=user.id)
            logging.info(f"Banned user {user.id} ({user.full_name})")
        except Exception as e:
            logging.error(f"Error banning {user.id}: {e}")
def main() -> None:
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(ChatMemberHandler(on_member_update, ChatMemberHandler.CHAT_MEMBER))
    app.run_polling(allowed_updates=["chat_member"])

if __name__ == "__main__":
    while True:
        try:
            main()
        except Exception as e:
            logging.error(f"Bot crashed with error:{e}. Restarting in 5 seconds. . .")
            time.sleep(5)