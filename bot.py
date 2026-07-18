import numpy as np
import yfinance as yf
import requests
import pandas as pd

assets = {
    "^SPX": "S&P 500 (Economia USA)",
    "NVDA": "Nvidia Corp (AI & Tech)",
    "TSLA": "Tesla Inc (Automotive & Energy)",
    "GC=F": "Oro (Bene Rifugio)",
    "BTC-USD": "Bitcoin (Crypto)"
}

report_testo = "🤖 **REPORT PREMIUM QUANTITATIVO** 🤖\n\n"

for ticker, nome_esteso in assets.items():
    try:
        dati = yf.download(ticker, period="3mo", progress=False)
        if isinstance(dati.columns, pd.MultiIndex): dati.columns = dati.columns.get_level_values(0)
        
        if len(dati) >= 20:
            massimo_20g = float(dati["High"].shift(1).rolling(window=20).max().iloc[-1])
            prezzo_attuale = float(dati["Close"].iloc[-1])
            
            if prezzo_attuale > massimo_20g:
                stato = "📈 **ACQUISTO (BUY)**"
                dettaglio = "Rottura rialzista dei massimi a 20 giorni!"
            else:
                stato = "😴 **ATTESA (HOLD)**"
                dettaglio = "Sotto i massimi. Restiamo liquidi al sicuro."
                
            report_testo += f"📦 **{nome_esteso}**\n"
            report_testo += f"💰 Prezzo: {prezzo_attuale:.2f}\n"
            report_testo += f"🚨 Segnale: {stato}\n"
            report_testo += f"⚙️ Analisi: _{dettaglio}_\n"
            report_testo += "-------------------------\n\n"
    except Exception as e:
        print(f"Errore su {ticker}: {e}")

report_testo += "💰 _Report automatico generato dal server Cloud._"

inizio = "https://api."
mezzo = "telegram.org/bot8610175231:AAFqauwHajHtOj07tGxx7PbaPvRDxs5fecU"
fine = "/sendMessage"
indirizzo_server = inizio + mezzo + fine

dati_telegram = {"chat_id": "@marcellotrading2026", "text": report_testo, "parse_mode": "Markdown"}
requests.post(indirizzo_server, json=dati_telegram)
print("🚀 Spedito nel canale!")
