"""Simulated real-time producer that posts sensor readings to the model server."""
import time, argparse, random, requests
from datetime import datetime

def sample_reading():
    # Simulate realistic ranges
    hour = datetime.now().hour
    # base speed depends on hour (rush hours lower)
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

def run(rate=1.0, url='http://localhost:8000/predict'):
    print(f"Sending to {url} at {rate} Hz")
    while True:
        rec = sample_reading()
        try:
            r = requests.post(url, json=rec, timeout=5)
            if r.status_code == 200:
                print('->', rec, '=>', r.json())
            else:
                print('->', r.status_code, r.text)
        except Exception as e:
            print('Request failed:', e)
        time.sleep(1.0/max(0.001, rate))

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--rate', type=float, default=1.0, help='samples per second')
    p.add_argument('--url', type=str, default='http://localhost:8000/predict')
    args = p.parse_args()
    run(rate=args.rate, url=args.url)
