import pandas as pd
import argparse
import time
import json
import yaml
import logging
import sys
import numpy as np

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--log-file", required=True)
    args = parser.parse_args()

    logging.basicConfig(
        filename=args.log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    start_time = time.time()

    try:
        logging.info("Job started")

        with open(args.config) as f:
            config = yaml.safe_load(f)

        seed = config["seed"]
        window = config["window"]
        version = config["version"]

        np.random.seed(seed)

        logging.info(f"Config loaded: {config}")

        # load data
        df = pd.read_csv(args.input, header=None)

        # cleaning
        df = df[0].str.split(",", expand=True)
        df.columns = df.iloc[0]
        df = df[1:].reset_index(drop=True)

        for col in ['open','high','low','close','volume_btc','volume_usd']:
            df[col] = df[col].astype(float)

        logging.info(f"Rows loaded: {len(df)}")

        # rolling mean
        df["rolling_mean"] = df["close"].rolling(window).mean()

        df = df.dropna()

        # signal
        df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)

        logging.info("Processing completed")

        # metrics
        rows_processed = len(df)
        signal_rate = df["signal"].mean()
        latency_ms = int((time.time() - start_time) * 1000)

        output = {
            "version": version,
            "rows_processed": rows_processed,
            "metric": "signal_rate",
            "value": float(round(signal_rate, 4)),
            "latency_ms": latency_ms,
            "seed": seed,
            "status": "success"
        }

        # save output
        with open(args.output, "w") as f:
            json.dump(output, f)

        logging.info(f"Metrics: {output}")
        logging.info("Job completed successfully")

        print(json.dumps(output))

    except Exception as e:
        error_output = {
            "version": "v1",
            "status": "error",
            "error_message": str(e)
        }

        with open(args.output, "w") as f:
            json.dump(error_output, f)

        logging.error(str(e))
        print(json.dumps(error_output))
        sys.exit(1)


if __name__ == "__main__":
    main()