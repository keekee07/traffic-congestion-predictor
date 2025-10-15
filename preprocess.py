"""Preprocessing utilities for incoming sensor records."""
import pandas as pd
import numpy as np

FEATURES = ['avg_speed','vehicle_count','occupancy','hour','rain']

def record_to_features(record):
    # record expected as dict with keys matching FEATURES (hour optional)
    r = {}
    r['avg_speed'] = float(record.get('avg_speed', 0.0))
    r['vehicle_count'] = int(record.get('vehicle_count', 0))
    r['occupancy'] = float(record.get('occupancy', 0.0))
    # if timestamp provided, extract hour; else use provided hour or 0
    if 'timestamp' in record:
        try:
            ts = pd.to_datetime(record['timestamp'])
            r['hour'] = int(ts.hour)
        except Exception:
            r['hour'] = int(record.get('hour',0))
    else:
        r['hour'] = int(record.get('hour',0))
    r['rain'] = int(record.get('rain',0))
    return pd.DataFrame([r])[FEATURES]
