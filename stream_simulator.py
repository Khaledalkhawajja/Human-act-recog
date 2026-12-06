"""Simulates a phone sending live sensor readings.

Reads the UCI HAR dataset one row (one 2.56-second window) at a time and prints it
with a short delay, as if a smartphone were streaming its data.

Usage:
    python stream_simulator.py                 # 20 readings, 0.5 s apart
    python stream_simulator.py --rows 100 --delay 1
"""
import argparse
import time
import pandas as pd


def main():
    # Everything lives inside main(), so running this script from a notebook
    # (%run) cannot overwrite the notebook's own variables such as df.
    parser = argparse.ArgumentParser()
    parser.add_argument('--file', default='data/uci_har.csv.gz')
    parser.add_argument('--rows', type=int, default=20, help='how many readings to send')
    parser.add_argument('--delay', type=float, default=0.5, help='seconds between readings')
    args = parser.parse_args()

    stream = pd.read_csv(args.file)
    stream = stream[(stream['split'] == 'test') & (stream['activity'] != 'laying')]  # unseen people, our 5 activities
    stream = stream.sample(frac=1, random_state=1).head(args.rows)                    # mix the activities

    for i, (_, row) in enumerate(stream.iterrows(), start=1):
        reading = row.drop(['split', 'activity']).to_dict()   # what the "sensor" sends
        print(f"reading {i}: subject {int(row['subject'])}, true activity = {row['activity']}, "
              f"{len(reading) - 1} features, e.g. tBodyAcc_mean_X = {reading['tBodyAcc_mean_X']:.3f}")
        time.sleep(args.delay)


if __name__ == '__main__':
    main()
