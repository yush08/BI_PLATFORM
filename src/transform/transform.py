import pandas as pd


def transform_data(datasets):
    """
    Cleans and transforms datasets.
    """

    cleaned = {}

    print("\nStarting Data Transformation...\n")

    for name, df in datasets.items():

        df = df.copy()

        before = len(df)

        df = df.drop_duplicates()

        after = len(df)

        """
        print(f"{name}")
        print(f"  Before : {before}")
        print(f"  After  : {after}")
        print(f"  Removed: {before - after}\n")
        """
        
        cleaned[name] = df

    return cleaned