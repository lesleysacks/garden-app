# Supported values for the command-line prompts
SUPPORTED_WEATHER = ("summer", "winter")
SUPPORTED_PLANT_TYPES = ("flower", "vegetable")

# Ask for and normalize the weather and plant type
weather = input("Enter weather (summer or winter): ").strip().lower()
plant_type = input("Enter plant type (flower or vegetable): ").strip().lower()

# Reject unsupported values with clear guidance
validation_errors = []
if weather not in SUPPORTED_WEATHER:
    validation_errors.append(
        f"Unsupported weather: {weather}. Choose summer or winter."
    )
if plant_type not in SUPPORTED_PLANT_TYPES:
    validation_errors.append(
        f"Unsupported plant type: {plant_type}. Choose flower or vegetable."
    )
if validation_errors:
    print("\n".join(validation_errors))
    raise SystemExit(1)

# Determine advice based on the weather
advice = ""
if weather == "summer":
    advice += "Water your plants regularly and provide some shade.\n"
elif weather == "winter":
    advice += "Protect your plants from frost with covers.\n"

# Determine advice based on the plant type
if plant_type == "flower":
    advice += "Use fertiliser to encourage blooms."
elif plant_type == "vegetable":
    advice += "Keep an eye out for pests!"

# Print the generated advice
print(advice)
