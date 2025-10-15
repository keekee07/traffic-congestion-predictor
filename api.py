"""FastAPI model server for congestion prediction."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import uvicorn
from preprocess import record_to_features

class SensorRecord(BaseModel):
    avg_speed: float
    vehicle_count: int
    occupancy: float
    hour: int = None
    timestamp: str = None
    rain: int = 0

app = FastAPI(title='Traffic Congestion Predictor')

model_bundle = None

@app.on_event('startup')
def load_model():
    global model_bundle
    try:
        model_bundle = joblib.load('model.pkl')
    except Exception as e:
        print('Could not load model.pkl — run `python train.py` first to create it.', e)
        model_bundle = None

@app.post('/predict')
def predict(record: SensorRecord):
    if model_bundle is None:
        raise HTTPException(status_code=503, detail='Model not available. Run training (python train.py) to create model.pkl')
    model = model_bundle['model']
    features = record_to_features(record.dict())
    proba = model.predict_proba(features)[0,1]
    pred = int(proba >= 0.5)
    return {'congested': pred, 'probability': float(proba), 'features': features.iloc[0].to_dict()}

if __name__ == '__main__':
    uvicorn.run('api:app', host='0.0.0.0', port=8000, reload=True)
