import os
from pathlib import Path

from dotenv import load_dotenv
from entsoe import EntsoePandasClient
import pandas as pd

load_dotenv()


def austria():
    """Dayahead price for Austria.
    
    Just for illustration purposes, not tested
    """
    api_key = os.getenv("ENTSOE_API_KEY")

    client = EntsoePandasClient(api_key=api_key)

    tz = "Europe/Vienna"
    file_country_label = "austria"

    start = pd.Timestamp("20220101", tz=tz)
    end = pd.Timestamp("20240801", tz=tz)

    country_code = "AT"

    out_path = (
        Path.home()
        / "data"
        / "interim"
    )

    dayahead = client.query_day_ahead_prices(country_code, start=start, end=end)
    file_name = f"dayahead_{file_country_label}_{start:%Y-%m-%d}_to_{end:%Y-%m-%d}.parquet"
    dayahead.to_parquet(out_path / file_name)

    load = client.query_load(country_code, start, end)
    file_name = f"load_{file_country_label}_{start:%Y-%m-%d}_to_{end:%Y-%m-%d}.parquet"
    load.to_parquet(out_path / file_name)

    load_forecast = client.query_load_forecast(country_code, start, end)
    file_name = f"load_forecast_{file_country_label}_{start:%Y-%m-%d}_to_{end:%Y-%m-%d}.parquet"
    load_forecast.to_parquet(out_path / file_name)

    wind_generation = client.query_generation(country_code, start, end, psr_type="B19")
    file_name = f"wind_generation_{file_country_label}_{start:%Y-%m-%d}_to_{end:%Y-%m-%d}.parquet"
    wind_generation.to_parquet(out_path / file_name)

    solar_generation = client.query_generation(country_code, start, end, psr_type="B16")
    file_name = f"solar_generation_{file_country_label}_{start:%Y-%m-%d}_to_{end:%Y-%m-%d}.parquet"
    solar_generation.to_parquet(out_path / file_name)
    
    wind_forecast = client.query_wind_and_solar_forecast(country_code, start=start, end=end, psr_type="B19")
    file_name = f"wind_forecast_{file_country_label}_{start:%Y-%m-%d}_to_{end:%Y-%m-%d}.parquet"
    wind_forecast.to_parquet(out_path / file_name)

    solar_forecast = client.query_wind_and_solar_forecast(country_code, start=start, end=end, psr_type="B16")
    file_name = f"solar_forecast_{file_country_label}_{start:%Y-%m-%d}_to_{end:%Y-%m-%d}.parquet"
    solar_forecast.to_parquet(out_path / file_name)


def main() -> int:
    path = Path("data") / "raw"
    csvs = path.glob("*.csv")
    for csv in csvs:
        data = pd.read_csv(csv)
        data.rename(columns={"CET": "time"}, inplace=True)
        data["time"] = pd.to_datetime(data["time"], utc=True).dt.tz_convert("Europe/Vienna")
        data.to_parquet(csv.with_suffix(".parquet"))

    return 0


if __name__ == "__main__":
    main()
