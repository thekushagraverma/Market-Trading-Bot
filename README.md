🔮 Polymarket Copy Trading Bot

A simple Python bot that monitors top traders on Polymarket and sends real-time alerts to Telegram whenever they make a new bet.

Built with: Python 🐍 and the Polymarket API.

🚀 How It Works

The bot constantly checks the public trade history of a specific "Whale" (a wealthy or successful trader).

It compares the latest trade with the last one it saw.

If there is a new trade, it instantly sends a notification to your Telegram with the details (Buy/Sell, Amount, Price, etc.).

🛠️ Prerequisites

Python 3.x installed

VS Code (or any code editor)

A Telegram account

📦 Setup Guide

1. Install Dependencies

You only need one external library for this to work:

pip install requests


2. Configure the Bot

Open main.py and update the configuration section with your own keys:

bot_token: Get this from @BotFather on Telegram.

my_chat_id: Get this by messaging your bot and visiting https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates.

trader_wallet: The wallet address (starting with 0x...) of the Polymarket user you want to track.

3. Run the Bot

Run the script in your terminal:

python main.py


You should see a "beep boop... Bot is online!" message on your Telegram.

📸 Screenshots

(Optional: You can add a screenshot of your Telegram alert here later!)

📝 To-Do / Future Improvements

[ ] Add support for tracking multiple traders at once.

[ ] Make the message format prettier with emojis.

[ ] (Advanced) Automatically place a trade when a notification comes in.

⚠️ Disclaimer

This project is for educational purposes only. Betting on prediction markets carries risk. Use this data responsibly!
