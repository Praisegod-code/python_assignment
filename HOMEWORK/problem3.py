def power_summary(**daily_hours):
    result = {}

    print(f"{'Day':<12} | {'Power (hrs)':^11} | {'Outage (hrs)':^12}")
    print("-" * 40)

    for day, hours in daily_hours.items():
        try:
            try:
                hours = float(hours)
            except (TypeError, ValueError):
                print(f"Warning: '{hours}' is not a valid number for {day}. Skipping.")
                continue

            if hours < 0 or hours > 24:
                raise ValueError(f"{day} hours must be between 0 and 24")

            outage = 24 - hours

            result[day] = {
                "with_power": hours,
                "outage": outage
            }

            print(f"{day:<12} | {hours:^11.0f} | {outage:^12.0f}")

        except ValueError as e:
            print(f"Error: {e}")
            continue

    return result


def fuel_cost(hours_without_power, litres_per_hour=0.8, price_per_litre=1200):
    if litres_per_hour <= 0 or price_per_litre <= 0:
        raise ValueError("invalid value")

    total = sum(hours_without_power) * litres_per_hour * price_per_litre
    return round(total, 2)


if __name__ == "__main__":
    summary = power_summary(
        Monday=6,
        Tuesday=10,
        Wednesday="unknown",
        Thursday=8,
        Friday=14
    )

    outage_hours = [summary[day]["outage"] for day in summary]
    cost = fuel_cost(outage_hours)

    print(f"\nEstimated fuel cost: ₦{cost}")