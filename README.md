# 🔮 Polymarket Copy Trading Telegram Bot

A simple Python bot that monitors top traders on [Polymarket](https://polymarket.com/) and sends real-time alerts to Telegram whenever they make a new bet.

**Built with:** Python 🐍 and the Polymarket API.

## 🚀 How It Works
1. The bot constantly checks the public trade history of a specific "Whale" (a wealthy or successful trader).
2. It compares the latest trade with the last one it saw.
3. If there is a new trade, it instantly sends a notification to your Telegram with the details (Buy/Sell, Amount, Price, etc.).

## 🛠️ Prerequisites
* Python 3.x installed
* VS Code (or any code editor)
* A Telegram account

## 📦 Setup Guide

### 1. Install Dependencies
You only need one external library for this to work:
```bash
pip install requests
