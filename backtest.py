
import pandas as pd

from forecast import baseline, festive_multipliers


def ape(actual, forecast):
    """Calculate absolute percentage error, in percent."""
    return abs(actual - forecast) / actual * 100


def run_backtest(weekly_data, sku_master, origins):
    """
    Backtest the forecasting model at historical origins.

    Each forecast uses only information available up to its origin.
    Actual future demand is attached only for evaluation.
    """

    results = []

    # Test each historical forecast origin
    for origin in origins:

        # Calculate festive multipliers using historical data only
        multipliers = festive_multipliers(
            origin, weekly_data, sku_master
        )

        # Select SKUs that existed by this forecast origin
        available_skus = (
            weekly_data[weekly_data["week_no"] <= origin]
            ["sku_id"]
            .unique()
        )

        products = sku_master[
            sku_master["sku_id"].isin(available_skus)
        ][["sku_id", "category"]].copy()

        # Calculate baseline for each SKU
        products["baseline_units"] = products["sku_id"].apply(
            lambda sku: baseline(
                sku, origin + 1, weekly_data
            )
        )

        # Keep only SKUs with a valid baseline
        products = products[
            products["baseline_units"].notna()
        ].copy()

        # Select the next four weeks
        future = weekly_data[
            (weekly_data["week_no"] > origin) &
            (weekly_data["week_no"] <= origin + 4)
        ][
            ["sku_id", "week_no", "week_start",
             "festival_label", "weekly_units"]
        ].copy()

        # Match future weeks with forecast SKUs
        forecast = products.merge(
            future,
            on="sku_id",
            how="inner"
        )

        # Calculate model festive multipliers
        forecast = forecast.merge(
            multipliers,
            on=["category", "festival_label"],
            how="left"
        )

        forecast["multiplier"] = (
            forecast["multiplier"].fillna(1.0)
        )

        # Model forecast includes festive uplift
        forecast["model_forecast_units"] = (
            forecast["baseline_units"] *
            forecast["multiplier"]
        )

        # No-uplift forecast uses baseline only
        forecast["no_uplift_forecast_units"] = (
            forecast["baseline_units"]
        )

        # Calculate errors against actual demand
        forecast["model_ape"] = forecast.apply(
            lambda row: ape(
                row["weekly_units"],
                row["model_forecast_units"]
            ),
            axis=1
        )

        forecast["no_uplift_ape"] = forecast.apply(
            lambda row: ape(
                row["weekly_units"],
                row["no_uplift_forecast_units"]
            ),
            axis=1
        )

        # Record the forecast origin
        forecast["origin"] = origin

        results.append(forecast)

    # Combine all backtest results
    backtest = pd.concat(results, ignore_index=True)

    # Select final columns
    backtest = backtest[
        [
            "origin",
            "sku_id",
            "category",
            "week_no",
            "week_start",
            "festival_label",
            "weekly_units",
            "baseline_units",
            "multiplier",
            "model_forecast_units",
            "no_uplift_forecast_units",
            "model_ape",
            "no_uplift_ape"
        ]
    ]

    return backtest


if __name__ == "__main__":

    weekly = pd.read_csv("data/weekly_demand.csv")
    sku = pd.read_csv("data/sku_master.csv")

    origins = [94, 113, 134]

    result = run_backtest(
        weekly,
        sku,
        origins
    )

    result.to_csv(
        "outputs/backtest.csv",
        index=False
    )

    print("Backtest shape:", result.shape)

    print("\nRows per origin:")
    print(result.groupby("origin").size())

    print("\nFirst 5 rows:")
    print(result.head().to_string(index=False))

    print("\nSaved: outputs/backtest.csv")
