
# SUNMITRA - Rooftop Solar Recommendation System

# Estimation assumptions
UNITS_PER_KW_PER_MONTH = 120
ROOF_AREA_PER_KW = 100
COST_PER_KW = 60000


def get_positive_number(message):
    while True:
        try:
            value = float(input(message))

            if value <= 0:
                print("Please enter a value greater than zero.")
            else:
                return value

        except ValueError:
            print("Invalid input. Please enter a number.")


def solar_recommendation():

    print("\n========================================")
    print("       SUNMITRA SOLAR ADVISOR")
    print("========================================")

    # Get user details
    monthly_bill = get_positive_number(
        "Enter your monthly electricity bill (Rs): "
    )

    electricity_rate = get_positive_number(
        "Enter electricity rate per unit (Rs): "
    )

    roof_area = get_positive_number(
        "Enter available rooftop area (sq.ft): "
    )

    # Calculate monthly electricity consumption
    monthly_units = monthly_bill / electricity_rate

    # Calculate required solar capacity
    required_capacity = monthly_units / UNITS_PER_KW_PER_MONTH

    # Calculate maximum capacity based on roof area
    roof_capacity = roof_area / ROOF_AREA_PER_KW

    # Select suitable capacity
    recommended_capacity = min(required_capacity, roof_capacity)

    # Calculate estimated generation
    monthly_generation = (
        recommended_capacity * UNITS_PER_KW_PER_MONTH
    )

    # Calculate estimated installation cost
    installation_cost = recommended_capacity * COST_PER_KW

    # Calculate estimated savings
    units_saved = min(monthly_units, monthly_generation)
    monthly_savings = units_saved * electricity_rate
    yearly_savings = monthly_savings * 12

    # Display report
    print("\n============== SOLAR REPORT ==============")

    print(f"Monthly electricity usage : {monthly_units:.2f} units")
    print(f"Required solar capacity   : {required_capacity:.2f} kW")
    print(f"Roof-supported capacity   : {roof_capacity:.2f} kW")
    print(f"Recommended solar capacity: {recommended_capacity:.2f} kW")

    print("------------------------------------------")

    print(f"Estimated monthly generation: {monthly_generation:.2f} units")
    print(f"Estimated installation cost : Rs. {installation_cost:.2f}")
    print(f"Estimated monthly savings   : Rs. {monthly_savings:.2f}")
    print(f"Estimated yearly savings    : Rs. {yearly_savings:.2f}")

    if roof_capacity < required_capacity:
        print("\nRecommendation:")
        print("Your available roof area may not support")
        print("the full solar capacity required.")

    else:
        print("\nRecommendation:")
        print("Your roof area is sufficient for the")
        print("estimated solar capacity.")

    print("\nNote:")
    print("This is an initial estimate, not a final quotation.")
    print("Actual generation and cost depend on location,")
    print("sunlight, shading, roof condition and installer rates.")
    print("Subsidies and export tariffs are not included.")

    print("===========================================")


if __name__ == "__main__":
    solar_recommendation()
