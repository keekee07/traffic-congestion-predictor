"""Generate newline-delimited JSON records to simulate a sensor output stream."""
import time, json, random
from datetime import datetime

def gen_one():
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

if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument('--rate', type=float, default=1.0, help='records per second')
    p.add_argument('--out', type=str, default='-', help='output file ("-" for stdout)')
    args = p.parse_args()
    try:
        while True:
            rec = gen_one()
            s = json.dumps(rec)
            if args.out == '-':
                print(s, flush=True)
            else:
                with open(args.out,'a',encoding='utf-8') as f:
                    f.write(s + '\n')
            time.sleep(1.0/max(0.001, args.rate))
    except KeyboardInterrupt:
        print('\nStopped')
