import pandas as pd


def prepare_total_charges(X):
    X = X.copy()

    X["TotalCharges"] = pd.to_numeric(
        X["TotalCharges"],
        errors="coerce"
    )

    missing = X["TotalCharges"].isna()

    invalid = missing & (X["tenure"] != 0)

    if invalid.any():
        raise ValueError(
            "tenure > 0 olan kayıtlarda eksik TotalCharges bulundu."
        )

    X.loc[missing, "TotalCharges"] = 0

    return X