
# TRANSFORMERPULSE
# Transformer Health Monitoring and Risk Assessment System

def get_positive_value(message):
    while True:
        try:
            value = float(input(message))

            if value < 0:
                print("Value cannot be negative.")
            else:
                return value

        except ValueError:
            print("Please enter a valid number.")


def calculate_health(temperature, current, voltage, oil_temperature):
    score = 100
    alerts = []

    # Temperature assessment
    if temperature > 90:
        score -= 35
        alerts.append("Critical transformer temperature.")
    elif temperature > 80:
        score -= 20
        alerts.append("High transformer temperature.")
    elif temperature > 70:
        score -= 10
        alerts.append("Temperature is above normal.")

    # Load current assessment (percentage of rated current)
    if current > 120:
        score -= 35
        alerts.append("Critical overload detected.")
    elif current > 100:
        score -= 20
        alerts.append("Transformer is overloaded.")
    elif current > 90:
        score -= 10
        alerts.append("Load current is approaching its limit.")

    # Voltage deviation assessment (percentage)
    if voltage > 110 or voltage < 90:
        score -= 25
        alerts.append("Critical voltage deviation.")
    elif voltage > 105 or voltage < 95:
        score -= 10
        alerts.append("Voltage deviation detected.")

    # Oil temperature assessment
    if oil_temperature > 85:
        score -= 25
        alerts.append("Critical oil temperature.")
    elif oil_temperature > 75:
        score -= 15
        alerts.append("High oil temperature.")

    score = max(0, score)

    return score, alerts


def display_report(temperature, current, voltage, oil_temperature):
    score, alerts = calculate_health(
        temperature,
        current,
        voltage,
        oil_temperature
    )

    print("\n========== TRANSFORMER HEALTH REPORT ==========")

    print(f"Transformer temperature : {temperature:.2f} °C")
    print(f"Load current            : {current:.2f} %")
    print(f"Voltage level           : {voltage:.2f} %")
    print(f"Oil temperature         : {oil_temperature:.2f} °C")

    print("-----------------------------------------------")
    print(f"Transformer health score: {score}/100")

    if score >= 80:
        print("Health status: GREEN - Healthy")
        print("Recommendation: Continue routine monitoring.")

    elif score >= 50:
        print("Health status: AMBER - Warning")
        print("Recommendation: Schedule transformer inspection.")

    else:
        print("Health status: RED - Critical")
        print("Recommendation: Arrange urgent expert inspection.")

    print("\n---------- DETECTED ALERTS ----------")

    if alerts:
        for alert in alerts:
            print("- " + alert)
    else:
        print("No abnormal conditions detected.")

    print("\nNote: This is an educational prototype.")
    print("Thresholds are illustrative, not certified limits.")
    print("Actual transformer assessment requires equipment")
    print("ratings, manufacturer limits and expert inspection.")
    print("===============================================")


def main():
    print("\n===============================================")
    print("             TRANSFORMERPULSE")
    print("       SMART TRANSFORMER MONITORING")
    print("===============================================")

    temperature = get_positive_value(
        "Enter transformer temperature (C): "
    )

    current = get_positive_value(
        "Enter load current (% of rated current): "
    )

    voltage = get_positive_value(
        "Enter voltage level (% of rated voltage): "
    )

    oil_temperature = get_positive_value(
        "Enter oil temperature (C): "
    )

    display_report(
        temperature,
        current,
        voltage,
        oil_temperature
    )


if __name__ == "__main__":
    main()
