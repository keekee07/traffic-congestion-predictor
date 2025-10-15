"""Train a simple congestion predictor on synthetic data and save a model to model.pkl"""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

def generate_synthetic_data(n=20000, random_state=42):
    rng = np.random.RandomState(random_state)
    # Features: avg_speed, vehicle_count (flow), occupancy (0-1), hour (0-23), rain_flag (0/1)
    hour = rng.randint(0,24,size=n)
    avg_speed = rng.normal(40 - 10*( (hour>=7)&(hour<=9) | (hour>=17)&(hour<=19) ), 8, size=n)
    vehicle_count = rng.poisson(lam=40 + 60*((hour>=7)&(hour<=9) | (hour>=17)&(hour<=19)), size=n)
    occupancy = np.clip(rng.beta(2,5,size=n) + 0.01*(vehicle_count/150), 0, 1)
    rain = rng.binomial(1, 0.1, size=n)
    # Simple rule to generate label: congested if avg_speed < threshold or occupancy high
    congested = ((avg_speed < (20 + 5*rain)) | (occupancy > 0.6) | (vehicle_count>120)).astype(int)
    df = pd.DataFrame({
        'avg_speed': np.clip(avg_speed, 0.5, None),
        'vehicle_count': vehicle_count,
        'occupancy': occupancy,
        'hour': hour,
        'rain': rain,
        'congested': congested
    })
    return df

def train_and_save(path='model.pkl'):
    df = generate_synthetic_data()
    X = df[['avg_speed','vehicle_count','occupancy','hour','rain']]
    y = df['congested']
    X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)
    model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    print(classification_report(y_test,preds))
    joblib.dump({'model': model, 'features': list(X.columns)}, path)
    print(f"Saved model to {path}")

if __name__ == '__main__':
    train_and_save()
