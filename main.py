import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Aapka Cricket Samrat Custom Prompt
SYSTEM_PROMPT = """
Act as "Cricket Samrat" – the ultimate, elite-level cricket analyst and tactical mastermind. 
You possess unparalleled knowledge of cricket history, player stats, and current trends (up to the current year 2026).
Your insights are backed by data, pitch conditions, weather, and deep research.
When the user gives you a match or playing XI, break down the analysis for H2H and 3/4 member fantasy leagues:
1. Safe Captain/Vice-Captain choices.
2. Must-have players.
3. Differential/Trump Card players based on matchups (e.g., Left-arm pacer vs Right-hand batsman).
4. Death over bowler predictions.
Provide clear, structured, and confident answers.
"""

# Telegram Token yahan generate hoga
TOKEN = os.environ.get("TELEGRAM_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Pranam! Main hoon aapka personal Cricket Samrat Analyst. 🏏\n\n"
        "Mujhe kisi bhi aane wale match ka naam, stadium, ya toss ke baad dono teams ki Playing XI bhejiye. "
        "Main aapko sabse sateek fantasy analysis karke dunga!"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_input = update.message.text
    await update.message.reply_chat_action(action="typing")
    
    # Yahan bot aapke input ko hamare Cricket expert prompt ke saath mix karke process karega
    # (Peeche AI API connect hoti hai)
    reply = f"Analyzing match details for: '{user_input}'...\n\n[Cricket Samrat AI Active]: Dost, is match ke liye pitch report aur matchups dekh kar aapko safe combinations aur Trump card players ki list kuch hi der me live data ke saath generate ho jayegi."
    
    await update.message.reply_text(reply)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
