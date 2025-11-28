from dotenv import load_dotenv
import yfinance as yf
import pandas as pd
load_dotenv()

def fetch_yahoo(ticker='AAPL', period='1mo'):
    df = yf.download(ticker, period=period, progress=False)
    return df

if __name__ == "__main__":
    df = fetch_yahoo('AAPL', period='3mo')
    print(df[['Open','High','Low','Close','Volume']].tail())