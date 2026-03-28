# MLOps Batch Pipeline - Rolling Mean Signal

## Overview
This project implements a reproducible batch pipeline that:
- Loads OHLCV data
- Computes rolling mean on close price
- Generates binary trading signal
- Outputs metrics JSON and logs

## How to Run

### Local
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log

### Docker
docker build -t mlops-task .
docker run --rm mlops-task

## Output Example

{
  "version": "v1",
  "rows_processed": 9996,
  "metric": "signal_rate",
  "value": 0.4991,
  "latency_ms": 95,
  "seed": 42,
  "status": "success"
}

## Features
- Config-driven execution (YAML)
- Deterministic runs (seed)
- Logging for observability
- Dockerized for deployment
