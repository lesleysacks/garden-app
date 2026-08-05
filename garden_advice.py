"""Generate gardening advice from validated command-line input."""


WEATHER_ADVICE = {
    "summer": "Water your plants regularly and provide some shade.",
    "winter": "Protect your plants from frost with covers.",
}

PLANT_ADVICE = {
    "flower": "Use fertiliser to encourage blooms.",
    "vegetable": "Keep an eye out for pests!",
}


def normalize_choice(value):
    """Return a case-insensitive choice without surrounding whitespace."""
    return value.strip().lower()


def get_validation_errors(weather, plant_type):
    """Return clear validation errors for unsupported input values."""
    errors = []
    if weather not in WEATHER_ADVICE:
        errors.append(
            f"Unsupported weather: {weather}. Choose summer or winter."
        )
    if plant_type not in PLANT_ADVICE:
        errors.append(
            f"Unsupported plant type: {plant_type}. "
            "Choose flower or vegetable."
        )
    return errors


def generate_advice(weather, plant_type):
    """Return the combined weather and plant advice for valid choices."""
    return f"{WEATHER_ADVICE[weather]}\n{PLANT_ADVICE[plant_type]}"


def main():
    """Prompt for choices, validate them, and print gardening advice."""
    weather = normalize_choice(
        input("Enter weather (summer or winter): ")
    )
    plant_type = normalize_choice(
        input("Enter plant type (flower or vegetable): ")
    )

    validation_errors = get_validation_errors(weather, plant_type)
    if validation_errors:
        print("\n".join(validation_errors))
        return 1

    print(generate_advice(weather, plant_type))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
