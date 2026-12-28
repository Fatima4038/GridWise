from fastapi import FastAPI

app = FastAPI(title="GridWise API")


# Sample energy readings
energy_data = [
    {"date": "2026-12-21", "consumption": 12.5},
    {"date": "2026-12-22", "consumption": 14.2},
    {"date": "2026-12-23", "consumption": 10.8},
    {"date": "2026-12-24", "consumption": 16.3},
    {"date": "2026-12-25", "consumption": 13.1},
    {"date": "2026-12-26", "consumption": 20.0}
]


@app.get("/")
def home():
    return {
        "message": "Welcome to GridWise Energy Monitoring System!"
    }


@app.get("/energy")
def get_energy_data():
    return {
        "unit": "kWh",
        "readings": energy_data
    }


@app.get("/energy/summary")
def get_energy_summary():

    total = sum(
        reading["consumption"] for reading in energy_data
    )

    average = total / len(energy_data)

    highest = max(
        energy_data,
        key=lambda reading: reading["consumption"]
    )

    lowest = min(
        energy_data,
        key=lambda reading: reading["consumption"]
    )

    return {
        "total_consumption": round(total, 2),
        "average_consumption": round(average, 2),
        "highest_consumption": highest,
        "lowest_consumption": lowest,
        "unit": "kWh"
    }