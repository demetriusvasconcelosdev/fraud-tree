import numpy as np
import pandas as pd

from .domain import targets, split_observations


def demo():
    rng = np.random.default_rng(42)
    df = pd.DataFrame(
        rng.normal(size=(600, 3)), columns="amount distance frequency".split()
    )
    score = df.eval("amount + distance + frequency - 2") + rng.normal(0, 0.45, len(df))
    df["fraud"] = (score > 0).astype(int)
    return df


def load(path=None):
    df = pd.read_csv(path) if path else demo()
    return split_observations(df)
