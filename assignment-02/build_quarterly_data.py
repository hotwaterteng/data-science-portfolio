"""Rebuild the quarterly source table for the Assignment 02 portfolio case study."""

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent
QUARTERS = pd.period_range("2019Q1", "2026Q2", freq="Q")
PAYMENT_COLUMNS = {
    "mobilePaymentTransactionValueForThePeriod": "mobile_turnover_mop_million",
    "mobilePaymentNumberOfTransactionForThePeriod": "mobile_transactions",
    "creditCardsTurnoverForThePeriod": "credit_turnover_mop_million",
    "creditCardsNumberOfTransactionsForThePeriod": "credit_transactions",
    "debitCardTurnoverForThePeriod": "debit_turnover_mop_million",
    "debitCardsNumberOfTransactionsForThePeriod": "debit_transactions",
}
RETAIL_COLUMNS = {
    1: ("總額", "retail_total_mop_million"),
    5: ("百貨", "department_stores_mop_million"),
    9: ("超級市場", "supermarkets_mop_million"),
    11: ("鐘錶及珠寶", "watches_clocks_jewellery_mop_million"),
    13: ("成人服裝", "adults_clothing_mop_million"),
}


def load_payments():
    raw = pd.read_excel(ROOT / "data/amcm-payment-statistics.xls", header=16)
    quarter = raw["quarter"].astype("string").str.extract(r"/(Q[1-4])$")[0]
    year = pd.to_numeric(raw["year"], errors="coerce").ffill().astype("Int64")
    periods = year.astype("string") + quarter
    selected = periods.isin(QUARTERS.astype(str))
    payments = raw.loc[selected, list(PAYMENT_COLUMNS)].rename(columns=PAYMENT_COLUMNS)
    payments.index = pd.PeriodIndex(periods[selected], freq="Q")
    payments = payments.apply(pd.to_numeric, errors="coerce")
    for method in ("mobile", "credit", "debit"):
        turnover = f"{method}_turnover_mop_million"
        count = f"{method}_transactions"
        payments[turnover] /= 1000
        payments[f"{method}_average_transaction_mop"] = (
            1_000_000 * payments[turnover] / payments[count].where(payments[count] > 0)
        )
    return payments


def load_retail():
    raw = pd.read_excel(ROOT / "data/dsec-retail-sales.xlsx", header=None)
    for column, (label, _) in RETAIL_COLUMNS.items():
        if raw.iat[2, column] != label or raw.iat[3, column] != "百萬澳門元":
            raise ValueError(f"Unexpected DSEC column or unit at column {column}")
    labels = raw[0].astype("string").str.extract(r"^(\d{4})年第([1-4])季$")
    periods = labels[0] + "Q" + labels[1]
    selected = periods.isin(QUARTERS.astype(str))
    retail = raw.loc[selected, list(RETAIL_COLUMNS)].rename(
        columns={column: name for column, (_, name) in RETAIL_COLUMNS.items()}
    )
    retail.index = pd.PeriodIndex(periods[selected], freq="Q")
    return retail.apply(pd.to_numeric, errors="coerce")


def main():
    payments = load_payments()
    retail = load_retail()
    for dataset in (payments, retail):
        if not dataset.index.sort_values().equals(QUARTERS):
            raise ValueError("Expected each quarter exactly once from 2019 Q1 to 2026 Q2.")
    combined = payments.join(retail, validate="one_to_one").sort_index()
    required = [
        "mobile_turnover_mop_million",
        "credit_turnover_mop_million",
        "debit_turnover_mop_million",
        "retail_total_mop_million",
    ]
    if combined[required].isna().any().any():
        raise ValueError("A required turnover or retail-sales value is missing.")
    combined.to_csv(ROOT / "data/macao-payments-and-retail.csv", index_label="quarter")


if __name__ == "__main__":
    main()
