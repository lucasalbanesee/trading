"""Score candidate pairs: ADF, half-life, Hurst."""
# import yfinance as yf
# from utils.statistics import adf_test, half_life
#
# pairs = ["EURGBP=X", "AUDNZD=X", "EURCHF=X"]
# for ticker in pairs:
#     s = yf.download(ticker, start="2019-01-01")["Close"].squeeze()
#     print(ticker, adf_test(s), "HL:", round(half_life(s), 1))
