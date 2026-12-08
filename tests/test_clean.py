import pandas as pd

from ads_ml.data.clean import clean


def test_data_on_clean():
    df = pd.DataFrame(
        {
            "price": [5000, 0, 5000, 7000],
            "year": [2015, 2015, 1900, 2018],
            "odometer": [90000, 90000, 90000, None],
            "condition": ["good", "good", "good", None],
        }
    )
    result = clean(df)

    assert list(result["price"]) == [5000, 7000]
    assert result["condition"].iloc[1] == "unknown"
