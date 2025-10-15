"""Alternative consumer that reads a newline json file produced by data_generator.py or reads stdin."""
import sys, json, requests, argparse

def run(input_path, url='http://localhost:8000/predict'):
    if input_path == '-':
        fh = sys.stdin
    else:
        fh = open(input_path,'r',encoding='utf-8')
    for line in fh:
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
        except Exception:
            continue
        try:
            r = requests.post(url, json=rec, timeout=5)
            print(r.json())
        except Exception as e:
            print('Failed to post:', e)

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('input', help='path to newline-json or - for stdin', default='-')
    p.add_argument('--url', default='http://localhost:8000/predict')
    args = p.parse_args()
    run(args.input, args.url)
