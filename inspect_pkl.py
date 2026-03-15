import pickle
try:
    with open('temp_predictor.pkl', 'rb') as f:
        mod = pickle.load(f)
except Exception as e:
    import traceback
    traceback.print_exc()
