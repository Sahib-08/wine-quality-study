import pandas as pd
import pytest

def data():
    return pd.read_csv("winequality-data.csv")

def test_free_SD_less_than_or_equal_to_total():
    df = data()
    assert (df["free.sulfur.dioxide"] <= df["total.sulfur.dioxide"]).all()

def test_ph_is_valid():
    df = data()
    assert (df["pH"].between(0, 14)).all()

def test_quality_between_1_and_10():
    df = data()
    assert (df["quality"].between(1, 10)).all()
