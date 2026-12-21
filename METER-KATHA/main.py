
# METER KATHA
# Smart Meter Analytics and Consumer Energy Insights

def get_readings():
    readings = []

    print("\nEnter daily electricity consumption.")
    print("Enter 7 days of readings in units (kWh).\n")

    for day in range(1, 8):
        while True:
            try:
                units = float(input(f"Day {day} consumption: "))

                if units < 0:
                    print("Consumption cannot be negative.")
                else:
                    readings.append(units)
                    break

            except ValueError:
                print("Please enter a valid number.")

    return readings


def analyse_consumption(readings, electricity_rate):
    total_units = sum(readings)
    average_units = total_units / len(readings)

    estimated_monthly_units = average_units * 30
    estimated_monthly_bill = estimated_monthly_units * electricity_rate

    # Detect unusual usage using average and standard deviation
    variance = sum(
        (units - average_units) ** 2 for units in readings
    ) / len(readings)

    standard_deviation = variance ** 0.5

    print("\n========== METER KATHA REPORT ==========")

    print(f"7-day consumption       : {total_units:.2f} units")
    print(f"Daily average           : {average_units:.2f} units")
    print(f"Estimated monthly usage : {estimated_monthly_units:.2f} units")
    print(f"Estimated monthly bill  : Rs. {estimated_monthly_bill:.2f}")

    print("\n---------- DAILY ANALYSIS ----------")

    for day, units in enumerate(readings, start=1):
        print(f"Day {day}: {units:.2f} units")

        if units > average_units + 2 * standard_deviation:
            print("  Warning: Unusually high consumption detected.")

    print("\n---------- ENERGY INSIGHTS ----------")

    highest_usage = max(readings)
    lowest_usage = min(readings)

    print(f"Highest daily usage: {highest_usage:.2f} units")
    print(f"Lowest daily usage : {lowest_usage:.2f} units")

    if highest_usage > average_units * 1.5:
        print("Suggestion: Check appliances used on high-consumption days.")

    if average_units > 10:
        print("Suggestion: Reduce unnecessary appliance usage.")
    else:
        print("Your average daily consumption is relatively low.")

    print("\nNote: Monthly bill is an estimate based on a")
    print("constant electricity rate. Actual tariffs may vary.")
    print("Anomaly detection is based only on these 7 readings.")
    print("========================================")


def main():
    print("\n========================================")
    print("       METER KATHA")
    print("   SMART ELECTRICITY ANALYTICS")
    print("========================================")

    while True:
        try:
            electricity_rate = float(
                input("\nEnter electricity rate per unit (Rs): ")
            )

            if electricity_rate <= 0:
                print("Rate must be greater than zero.")
            else:
                break

        except ValueError:
            print("Please enter a valid rate.")

    readings = get_readings()
    analyse_consumption(readings, electricity_rate)


if __name__ == "__main__":
    main()
