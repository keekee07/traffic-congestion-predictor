# Traffic Congestion Predictor — End-to-End Project

This project is a complete, minimal end-to-end example that simulates a real-time traffic data pipeline and a congestion prediction service you can run locally in VS Code PowerShell.

## What you'll find
- `data_generator.py` — Simulates real-time vehicle/sensor data and writes to stdout or a file.
- `preprocess.py` — Preprocessing utilities and feature engineering.
- `train.py` — Generates synthetic historical data, trains a RandomForest model, and saves `model.pkl`.
- `api.py` — FastAPI-based model server exposing `/predict` for real-time inference.
- `producer.py` — Simulated producer that posts streaming samples to the API for inference (acts as "real-time" traffic).
- `consumer.py` — Example consumer that reads from `data_generator.py` output and posts to the API (alternate usage).
- `requirements.txt` — Python dependencies.
- `run_all.ps1` — PowerShell script with step-by-step commands to run everything in order.
- `.vscode/launch.json` — VS Code launch configuration to run the FastAPI server.
- `utils/` — small helper module (created as `preprocess.py` here).
- `examples/sample_requests.sh` — curl examples.

## Quick start (PowerShell)
1. Create and activate venv:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. Train model:
   ```powershell
   python train.py
   ```
   This creates `model.pkl`.
3. Start API (in new terminal):
   ```powershell
   uvicorn api:app --reload --port 8000
   ```
4. In another terminal, run the producer to send simulated real-time data:
   ```powershell
   python producer.py --rate 1
   ```
   This will send one sample per second to `http://localhost:8000/predict` and print responses.

## Notes
- The project uses synthetic data generator because live sensor access is out-of-scope.
- You can replace the generator with a real data source or Kafka/MQTT if you like.
- For demo, model is a RandomForest trained on synthetic features (speed, flow, occupancy, hour).

Have fun! If you want Dockerfiles, Kafka examples, or a dashboard (Streamlit), tell me and I can add them.


## GitHub Actions CI

This repository includes `.github/workflows/ci.yml` which:

- Runs unit tests with `pytest`.
- Builds the API Docker image.
- Runs `docker compose up` to start Kafka, Zookeeper, API, and consumer.
- Performs a smoke test by posting a sample payload to `/predict`.

Push to `main` and GitHub Actions will execute the workflow.
