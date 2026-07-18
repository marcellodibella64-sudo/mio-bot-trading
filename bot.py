import numpy as np
import yfinance as yf
import requests
import pandas as pd
import time
from datetime import datetime

print("🚀 MOTORE GIORNALIERO AUTOMATICO ACCESO SU KOYEB!")

while True:
    try:
        # Controlliamo l'orario del server. Le 22:05 italiane corrispondono alle 20:05 UTC
        ora_attuale = datetime.utcnow().strftime("%H:%M")
        
        if ora_attuale == "20:05":
            print(f"⏰ Orario scattato ({ora_attuale} UTC)! Avvio scansione giornaliera...")
            
            assets = {
                "^SPX": "S&P 500 (Economia USA)",
                "NVDA": "Nvidia Corp (AI & Tech)",
                "TSLA": "Tesla Inc (Automotive & Energy)",
                "GC=F": "Oro (Bene Rifugio)",
                "BTC-USD": "Bitcoin (Crypto)"
            }

            report_testo = "🤖 **REPORT PREMIUM QUANTITATIVO** 🤖\\n\\n"

            for ticker, nome_esteso in assets.items():
                # Scarichiamo il grafico GIORNALIERI (1d) degli ultimi 3 mesi
                dati = yf.download(ticker, interval="1d", period="3mo", progress=False)
                if isinstance(dati.columns, pd.MultiIndex): dati.columns = dati.columns.get_level_values(0)
                
                if len(dati) >= 20:
                    # Calcolo sui 20 giorni reali di borsa
                    massimo_20g = float(dati["High"].shift(1).rolling(window=20).max().iloc[-1])
                    prezzo_attuale = float(dati["Close"].iloc[-1])
                    
                    if prezzo_attuale > massimo_20g:
                        stato = "📈 **ACQUISTO (BUY)**"
                        dettaglio = "Rottura rialzista dei massimi a 20 giorni!"
                    else:
                        stato = "😴 **ATTESA (HOLD)**"
                        dettaglio = "Sotto i massimi a 20 giorni. Restiamo liquidi."
                        
                    report_testo += f"📦 **{nome_esteso}**\\n"
                    report_testo += f"💰 Prezzo: {prezzo_attuale:.2f}\\n"
                    report_testo += f"🚨 Segnale: {stato}\\n"
                    report_testo += f"⚙️ Analisi: _{dettaglio}_\\n"
                    report_testo += "-------------------------\\n\\n"

            report_testo += "💰 _Report automatico giornaliero a mercati chiusi._"

            inizio = "https://api."
            mezzo = "telegram.org/bot8610175231:AAFqauwHajHtOj07tGxx7PbaPvRDxs5fecU"
            fine = "/sendMessage"
            indirizzo_server = inizio + mezzo + fine

            # Evitiamo doppie spedizioni nello stesso minuto
            time.sleep(60)
            
    except Exception as e:
        print(f"Errore nel ciclo: {e}")
        
    # Il Bot controlla l'orologio ogni 30 secondi rimanendo leggerissimo
    time.sleep(30)
