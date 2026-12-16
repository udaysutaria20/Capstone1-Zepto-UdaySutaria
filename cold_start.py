
import pandas as pd
import numpy as np

from forecast import festive_multipliers


def get_cold_start_baselines(weekly_data, sku_ids, origin=144):
    """Calculate cold-start baselines using available non-festive weeks."""

    results = []

    for sku_id in sku_ids:
        history = weekly_data[
            (weekly_data["sku_id"] == sku_id)
            & (weekly_data["week_no"].between(origin - 11, origin))
            & (weekly_data["is_festive_week"] == 0)
        ]

        values = history["weekly_units"].dropna()

        results.append({
            "sku_id": sku_id,
            "n_weeks": len(values),
            "baseline_units": values.mean(),
            "sample_std": values.std(ddof=1)
        })

    return pd.DataFrame(results)


def main():
    weekly = pd.read_csv("data/weekly_demand.csv")
    sku = pd.read_csv("data/sku_master.csv")
    calendar = pd.read_csv("data/calendar.csv")

    origin = 144

    # Identify SKUs with fewer than four non-festive observations.
    cold_history = weekly[
        (weekly["week_no"].between(133, 144))
        & (weekly["is_festive_week"] == 0)
    ]

    counts = (
        cold_history.groupby("sku_id")["weekly_units"]
        .count()
    )

    cold_skus = counts[counts < 4].index.tolist()

    baselines = get_cold_start_baselines(
        weekly, cold_skus, origin
    )

    # Get category-level festive multipliers.
    multipliers = festive_multipliers(
        origin, weekly, sku
    )

    # Get future weeks, one row per week.
    future_calendar = (
        calendar[calendar["week_no"].between(145, 148)]
        [["week_no", "festival_label"]]
        .drop_duplicates()
    )

    # Forecast each cold-start SKU.
    forecast_rows = []

    for _, base in baselines.iterrows():

        sku_id = base["sku_id"]

        category = sku.loc[
            sku["sku_id"] == sku_id, "category"
        ].iloc[0]

        price_rows = weekly[
            (weekly["sku_id"] == sku_id)
            & (weekly["week_no"] <= origin)
        ].dropna(subset=["price_inr"])

        price = price_rows.sort_values(
            "week_no"
        )["price_inr"].iloc[-1]

        for _, week in future_calendar.iterrows():

            label = week["festival_label"]

            if pd.isna(label):
                multiplier = 1.0
            else:
                match = multipliers[
                    (multipliers["category"] == category)
                    & (multipliers["festival_label"] == label)
                ]

                multiplier = (
                    match["multiplier"].iloc[0]
                    if not match.empty else 1.0
                )

            forecast_units = (
                base["baseline_units"] * multiplier
            )

            forecast_rows.append({
                "sku_id": sku_id,
                "week_no": week["week_no"],
                "festival_label": label,
                "n_weeks": base["n_weeks"],
                "baseline_units": base["baseline_units"],
                "multiplier": multiplier,
                "forecast_units": forecast_units,
                "price_inr": price,
                "value_inr": forecast_units * price
            })

    cold_forecast = pd.DataFrame(forecast_rows)

    cold_forecast.to_csv(
        "outputs/forecast_cold_start.csv",
        index=False
    )

    # Calculate baseline uncertainty using sample standard deviation.
    intervals = baselines.copy()

    intervals["standard_error"] = (
        intervals["sample_std"]
        / np.sqrt(intervals["n_weeks"])
    )

    intervals["lower_units"] = (
        intervals["baseline_units"]
        - 1.96 * intervals["standard_error"]
    )

    intervals["upper_units"] = (
        intervals["baseline_units"]
        + 1.96 * intervals["standard_error"]
    )

    intervals.to_csv(
        "outputs/cold_start_baseline_intervals.csv",
        index=False
    )

    # Navratri reality check for weeks 143 and 144.
    reality_rows = []

    for _, base in baselines.iterrows():

        sku_id = base["sku_id"]

        category = sku.loc[
            sku["sku_id"] == sku_id, "category"
        ].iloc[0]

        actual_history = weekly[
            (weekly["sku_id"] == sku_id)
            & (weekly["week_no"].isin([143, 144]))
        ]

        match = multipliers[
            (multipliers["category"] == category)
            & (multipliers["festival_label"] == "Navratri")
        ]

        multiplier = (
            match["multiplier"].iloc[0]
            if not match.empty else 1.0
        )

        predicted = base["baseline_units"] * multiplier

        for _, actual in actual_history.iterrows():

            if pd.notna(actual["weekly_units"]):
                actual_units = actual["weekly_units"]

                reality_rows.append({
                    "sku_id": sku_id,
                    "week_no": actual["week_no"],
                    "category": category,
                    "baseline_units": base["baseline_units"],
                    "multiplier": multiplier,
                    "forecast_units": predicted,
                    "weekly_units": actual_units,
                    "ape": abs(
                        actual_units - predicted
                    ) / actual_units * 100
                })

    reality = pd.DataFrame(reality_rows)

    reality.to_csv(
        "outputs/cold_start_navratri_check.csv",
        index=False
    )

    print("Cold-start SKUs:", cold_skus)
    print("Cold-start forecast shape:", cold_forecast.shape)
    print("\nCold-start forecast:")
    print(cold_forecast.to_string(index=False))

    print("\nBaseline intervals:")
    print(intervals.to_string(index=False))

    print("\nNavratri reality check:")
    print(reality.to_string(index=False))

    print(
        "\nMean Navratri APE:",
        round(reality["ape"].mean(), 2), "%"
    )


if __name__ == "__main__":
    main()
