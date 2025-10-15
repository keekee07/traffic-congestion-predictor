# Example curl requests (Linux / WSL / Git Bash)
curl -X POST http://localhost:8000/predict -H 'Content-Type: application/json' -d '{"avg_speed": 15, "vehicle_count": 120, "occupancy":0.7, "timestamp":"2025-10-16T08:30:00", "rain":0}'
