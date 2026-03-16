"""
Module 2 — Drill 2: Learner Test File

Write your two pytest test functions below.
The autograder will run these as part of the CI check.
"""

import pandas as pd
import numpy as np
from drill_functions import clean_column, compute_revenue


def test_clean_column():
    # Create a Series with NaN
    data = pd.Series([10, 20, np.nan, 40])

    # Call the function
    cleaned = clean_column(data)

    # Assert no NaN values remain
    assert cleaned.isna().sum() == 0

    # Assert the NaN was filled with the median
    expected_median = data.median()
    assert cleaned.iloc[2] == expected_median


def test_compute_revenue():
    # Create quantity and price Series
    quantity = pd.Series([2, 3, 4])
    price = pd.Series([10, 20, 30])

    # Call the function
    revenue = compute_revenue(quantity, price)

    # Expected result
    expected = pd.Series([20, 60, 120])

    # Assert equality
    assert revenue.equals(expected)