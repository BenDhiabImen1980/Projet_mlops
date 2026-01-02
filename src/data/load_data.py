from datasets import load_dataset
import pandas as pd
import os

def load_sst2():
    dataset = load_dataset("sst2")

    os.makedirs("data/raw", exist_ok=True)

    pd.DataFrame(dataset["train"]).to_csv(
        "data/raw/train.csv", index=False
    )
    pd.DataFrame(dataset["validation"]).to_csv(
        "data/raw/validation.csv", index=False
    )
    pd.DataFrame(dataset["test"]).to_csv(
        "data/raw/test.csv", index=False
    )

    print("✅ Dataset SST-2 importé avec succès")

if __name__ == "__main__":
    load_sst2()