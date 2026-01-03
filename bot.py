import telebot
import yfinance as yf
import time

API_TOKEN = '8003402314:AAFC1b-GgC6R3-MbVv0tt9XL2yttlQiKbtQ'
MY_CHAT_ID = '7318320073'

bot = telebot.TeleBot(API_TOKEN)

def get_market_signal():
    try:
        ticker = yf.Ticker("EURUSD=X")
        data = ticker.history(period="1d", interval="1m")
        if data.empty or len(data) < 2:
            return None, None
        current_price = data['Close'].iloc[-1]
        previous_price = data['Close'].iloc[-2]
        if current_price > previous_price:
            return "BUY 🟢", current_price
        elif current_price < previous_price:
            return "SELL 🔴", current_price
        return None, None
    except:
        return None, None

def run_bot():
    try:
        bot.send_message(MY_CHAT_ID, "🚀 تم تشغيل بوت كوتكس بنجاح وهو الآن يراقب السوق..")
    except:
        pass
    
    while True:
        signal, entry_price = get_market_signal()
        if signal:
            msg = bot.send_message(MY_CHAT_ID, f"🔔 **إشارة جد
