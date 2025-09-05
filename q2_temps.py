import os
import csv
import math

TEMPERATURES_FOLDER = "temperatures"

def load_all_data():
    """Load all CSV files into a list of dicts"""
    all_data = []
    for file in os.listdir(TEMPERATURES_FOLDER):
        if file.endswith(".csv"):
            filepath = os.path.join(TEMPERATURES_FOLDER, file)
            with open(filepath, "r") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    try:
                        temp = float(row["Temperature"])
                        station = row["Station"]
                        date = row["Date"]
                        all_data.append({"Station": station, "Date": date, "Temperature": temp})
                    except:
                        continue  # skip rows with bad/missing data
    return all_data

def month_to_season(month):
    month = int(month)
    if month in [12, 1, 2]:
        return "Summer"
    elif month in [3, 4, 5]:
        return "Autumn"
    elif month in [6, 7, 8]:
        return "Winter"
    else:
        return "Spring"

def calculate_seasonal_average(data):
    seasons = {"Summer": [], "Autumn": [], "Winter": [], "Spring": []}
    for row in data:
        month = int(row["Date"].split("-")[1])  # assumes YYYY-MM-DD
        season = month_to_season(month)
        seasons[season].append(row["Temperature"])

    with open("average_temp.txt", "w") as f:
        for season, temps in seasons.items():
            if temps:
                avg = sum(temps) / len(temps)
                f.write(f"{season}: {avg:.1f}°C\n")

def calculate_temperature_range(data):
    station_stats = {}
    for row in data:
        st = row["Station"]
        t = row["Temperature"]
        if st not in station_stats:
            station_stats[st] = {"min": t, "max": t}
        else:
            station_stats[st]["min"] = min(station_stats[st]["min"], t)
            station_stats[st]["max"] = max(station_stats[st]["max"], t)

    max_range = -1
    top_stations = []
    for st, stats in station_stats.items():
        r = stats["max"] - stats["min"]
        if r > max_range:
            max_range = r
            top_stations = [(st, stats)]
        elif r == max_range:
            top_stations.append((st, stats))

    with open("largest_temp_range_station.txt", "w") as f:
        for st, stats in top_stations:
            f.write(f"{st}: Range {max_range:.1f}°C (Max: {stats['max']:.1f}°C, Min: {stats['min']:.1f}°C)\n")

def calculate_temperature_stability(data):
    station_temps = {}
    for row in data:
        st = row["Station"]
        t = row["Temperature"]
        station_temps.setdefault(st, []).append(t)

    stds = {}
    for st, temps in station_temps.items():
        mean = sum(temps) / len(temps)
        variance = sum((x - mean) ** 2 for x in temps) / len(temps)
        stds[st] = math.sqrt(variance)

    min_std = min(stds.values())
    max_std = max(stds.values())

    with open("temperature_stability_stations.txt", "w") as f:
        for st, val in stds.items():
            if abs(val - min_std) < 1e-6:
                f.write(f"Most Stable: {st}: StdDev {val:.1f}°C\n")
        for st, val in stds.items():
            if abs(val - max_std) < 1e-6:
                f.write(f"Most Variable: {st}: StdDev {val:.1f}°C\n")

def main():
    data = load_all_data()
    calculate_seasonal_average(data)
    calculate_temperature_range(data)
    calculate_temperature_stability(data)

if __name__ == "__main__":
    main()
