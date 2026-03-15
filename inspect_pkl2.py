import pandas as pd

try:
    print("Trying pandas read_pickle...")
    df = pd.read_pickle('temp_predictor.pkl')
    print("Loaded with pandas. Type:", type(df))
except Exception as e:
    print("Pandas read_pickle failed:", e)
