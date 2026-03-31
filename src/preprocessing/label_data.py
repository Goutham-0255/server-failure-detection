import pandas as pd

INPUT_FILE = "data/metrics.csv"
OUTPUT_FILE = "data/labeled_metrics.csv"


def label_row(row):
    if row["cpu_usage"] > 70 or row["memory_usage"] > 80:
        return 1  # failure
    return 0  # normal


def main():
    df = pd.read_csv(INPUT_FILE)

    df["label"] = df.apply(label_row, axis=1)

    df.to_csv(OUTPUT_FILE, index=False)

    print("Labeled data saved to:", OUTPUT_FILE)
    print(df.tail())


if __name__ == "__main__":
    main()
