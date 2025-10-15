"""Kafka consumer: reads JSON records from 'traffic' topic and posts to the model API."""
from kafka import KafkaConsumer
import json, requests
import time

def run(broker='kafka:9092', topic='traffic', api_url='http://api:8000/predict'):
    print(f'Connecting to Kafka {broker}, topic {topic}')
    consumer = KafkaConsumer(topic,
                             bootstrap_servers=[broker],
                             auto_offset_reset='earliest',
                             enable_auto_commit=True,
                             value_deserializer=lambda v: json.loads(v.decode('utf-8')))
    for msg in consumer:
        rec = msg.value
        try:
            r = requests.post(api_url, json=rec, timeout=5)
            print('Posted to API:', r.status_code, r.json() if r.status_code==200 else r.text)
        except Exception as e:
            print('Failed to post to API:', e)
            time.sleep(1)
if __name__ == '__main__':
    run()
