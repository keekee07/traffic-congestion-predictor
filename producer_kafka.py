"""Kafka producer: sends JSON records to 'traffic' topic."""
import json, time, argparse
from datetime import datetime
from kafka import KafkaProducer
import random

def sample_reading():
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

def run(broker='kafka:9092', topic='traffic', rate=1.0):
    print(f'Connecting to Kafka broker {broker}')
    producer = KafkaProducer(bootstrap_servers=[broker],
                             value_serializer=lambda v: json.dumps(v).encode('utf-8'))
    try:
        while True:
            rec = sample_reading()
            producer.send(topic, rec)
            print('Sent:', rec)
            time.sleep(1.0/max(0.001, rate))
    except KeyboardInterrupt:
        print('Stopped')
    finally:
        producer.flush()
        producer.close()

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--rate', type=float, default=1.0)
    p.add_argument('--broker', default='kafka:9092')
    p.add_argument('--topic', default='traffic')
    args = p.parse_args()
    run(broker=args.broker, topic=args.topic, rate=args.rate)
