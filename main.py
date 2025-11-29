import requests
import time

# 1. Your Bot Token
BOT_TOKEN = " BOT_TOKEN_HERE "
# 2. Your Chat ID
CHAT_ID = 123456789
# 3. The Trader's Address
TRADER_ADDRESS = " TRADER_ADDRESS_HERE "

# --- SETUP ---
POLY_API_URL = "https://data-api.polymarket.com/trades"

def send_telegram_message(message):
    """Sends a message to your Telegram via the bot."""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"Failed to send Telegram message: {e}")

def get_latest_trades():
    """Asks Polymarket for the latest trades of the user."""
    params = {
        "user": TRADER_ADDRESS,
        "limit": 5  # Just get the last 5 trades
    }
    try:
        response = requests.get(POLY_API_URL, params=params)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"API Error: {response.status_code}")
            return []
    except Exception as e:
        print(f"Connection Error: {e}")
        return []

# --- MAIN LOOP ---
print("Bot is running... Monitoring trades.")
send_telegram_message("🤖 Bot started! Watching for trades...")
send_telegram_message("✅ System Check: Messages are working!")

# We need to remember the last trade we saw so we don't repeat alerts
last_seen_trade_id = None

while True:
    try:
        trades = get_latest_trades()
        
        if trades:
            # The API usually returns newest first. Let's look at the very first one.
            latest_trade = trades[0]
            
            # Print raw data to terminal so you can see it working
            print(f"DEBUG - Checking Trade ID: {latest_trade.get('id')}")
            
            trade_id = latest_trade.get("id")
            
            # If this is a new trade we haven't seen yet
            # AND it's not the very first time we are running the loop
            if last_seen_trade_id and trade_id != last_seen_trade_id:
                
                # Extract info
                asset = latest_trade.get("outcome", latest_trade.get("asset", "Unknown"))
                side = latest_trade.get("side", "TRADE")
                size = str(latest_trade.get("size", "0"))
                price = str(latest_trade.get("price", "0"))
                
                # Send Alert
                message = f"🚨 NEW TRADE ALERT!\n\nAction: {side}\nAsset: {asset}\nSize: {size}\nPrice: {price}"
                send_telegram_message(message)
                print("Alert sent to Telegram!")

            # Update our memory
            last_seen_trade_id = trade_id
        
        # Wait 10 seconds before checking again
        time.sleep(10)

    except Exception as e:
        print(f"Loop Error: {e}")
        time.sleep(10)
