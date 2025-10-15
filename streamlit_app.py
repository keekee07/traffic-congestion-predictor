"""Streamlit dashboard to display live predictions by querying the API."""
import streamlit as st
import requests, time, threading, json
from datetime import datetime
import random

st.set_page_config(page_title='Traffic Congestion Live', layout='wide')
st.title('Traffic Congestion — Live Predictions')

API_URL = st.sidebar.text_input('Model API URL', 'http://localhost:8000/predict')

def gen_sample():
    hour = datetime.now().hour
    base = 45 - 15*(hour in range(7,10) or hour in range(17,20))
    avg_speed = max(2.0, random.gauss(base, 6))
    vehicle_count = max(1, int(random.gauss(40 + (60 if hour in range(7,10) or hour in range(17,20) else 0), 15)))
    occupancy = min(1.0, max(0.0, random.betavariate(2,5) + 0.01*(vehicle_count/150)))
    rain = 1 if random.random() < 0.1 else 0
    return {
        'avg_speed': round(avg_speed,2),
        'vehicle_count': int(vehicle_count),
        'occupancy': round(occupancy,3),
        'timestamp': datetime.now().isoformat(),
        'rain': rain
    }

placeholder = st.empty()
running = st.checkbox('Auto-send every second', value=False)
if st.button('Send one sample'):
    rec = gen_sample()
    r = requests.post(API_URL, json=rec)
    st.write('Request:', rec)
    st.write('Response:', r.json())

if running:
    for i in range(1000):
        rec = gen_sample()
        try:
            r = requests.post(API_URL, json=rec, timeout=3)
            placeholder.write({'req': rec, 'resp': r.json()})
        except Exception as e:
            placeholder.write({'req': rec, 'error': str(e)})
        time.sleep(1)
