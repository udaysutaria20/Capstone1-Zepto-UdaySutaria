
import pandas as pd


def baseline(sku_id, week_no, weekly_data):
    """
    Calculate average non-festive demand from the previous 12 weeks.
    At least 4 valid weeks are required.
    """

    previous_weeks = weekly_data[
        (weekly_data["sku_id"] == sku_id) &
        (weekly_data["week_no"] >= week_no - 12) &
        (weekly_data["week_no"] < week_no)
    ]

    normal_weeks = previous_weeks[
        (previous_weeks["is_festive_week"] == 0) &
        (previous_weeks["weekly_units"].notna())
    ]

    if len(normal_weeks) < 4:
        return None

    return normal_weeks["weekly_units"].mean()


def festive_multipliers(origin, weekly_data, sku_master):
    """
    Calculate category-level festive multipliers using historical data.
    """

    data = weekly_data.merge(
        sku_master[["sku_id", "category"]],
        on="sku_id",
        how="left"
    )

    festive_data = data[
        (data["is_festive_week"] == 1) &
        (data["week_no"] <= origin)
    ].copy()

    festive_data["baseline_units"] = festive_data.apply(
        lambda row: baseline(
            row["sku_id"],
            row["week_no"],
            weekly_data
        ),
        axis=1
    )

    festive_data = festive_data[
        festive_data["baseline_units"].notna() &
        (festive_data["baseline_units"] > 0) &
        festive_data["weekly_units"].notna()
    ]

    festive_data["festive_ratio"] = (
        festive_data["weekly_units"] /
        festive_data["baseline_units"]
    )

    multipliers = (
        festive_data
        .groupby(["category", "festival_label"])["festive_ratio"]
        .mean()
        .reset_index(name="multiplier")
    )

    return multipliers


def make_forecast(origin, weekly_data, sku_master, calendar):
    """
    Generate a four-week SKU-level forecast.
    """

    multipliers = festive_multipliers(
        origin, weekly_data, sku_master
    )

    future_weeks = calendar[
        (calendar["week_no"] > origin) &
        (calendar["week_no"] <= origin + 4)
    ][["week_no", "week_start", "festival_label"]].drop_duplicates()

    prices = (
        weekly_data[weekly_data["week_no"] <= origin]
        .sort_values("week_no")
        .drop_duplicates("sku_id", keep="last")
        [["sku_id", "price_inr"]]
    )

    products = sku_master[["sku_id", "category"]].copy()

    products["baseline_units"] = products["sku_id"].apply(
        lambda sku: baseline(
            sku, origin + 1, weekly_data
        )
    )

    products = products[
        products["baseline_units"].notna()
    ].copy()

    forecast = products.merge(
        future_weeks,
        how="cross"
    )

    forecast = forecast.merge(
        multipliers,
        on=["category", "festival_label"],
        how="left"
    )

    forecast["multiplier"] = forecast["multiplier"].fillna(1.0)

    forecast["forecast_units"] = (
        forecast["baseline_units"] * forecast["multiplier"]
    )

    forecast = forecast.merge(
        prices,
        on="sku_id",
        how="left"
    )

    forecast["value_inr"] = (
        forecast["forecast_units"] * forecast["price_inr"]
    )

    forecast = forecast[
        [
            "sku_id",
            "week_no",
            "week_start",
            "festival_label",
            "baseline_units",
            "multiplier",
            "forecast_units",
            "price_inr",
            "value_inr"
        ]
    ]

    return forecast.sort_values(
        ["sku_id", "week_no"]
    ).reset_index(drop=True)


if __name__ == "__main__":

    weekly = pd.read_csv("data/weekly_demand.csv")
    sku = pd.read_csv("data/sku_master.csv")
    calendar = pd.read_csv("data/calendar.csv")

    print("SKU001 baseline:", baseline("SKU001", 145, weekly))
    print("SKU031 baseline:", baseline("SKU031", 145, weekly))

    forecast = make_forecast(
        144, weekly, sku, calendar
    )

    forecast.to_csv(
        "outputs/forecast_next4w.csv",
        index=False
    )

    print("\nForecast shape:", forecast.shape)

    summary = (
        forecast.groupby("week_no")
        .agg(
            total_units=("forecast_units", "sum"),
            total_value_inr=("value_inr", "sum")
        )
        .reset_index()
    )

    print("\nWeekly Forecast Summary:")
    print(summary.to_string(index=False))
