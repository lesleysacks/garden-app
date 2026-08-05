import subprocess
import sys
import unittest
from pathlib import Path

from garden_advice import (
    generate_advice,
    get_validation_errors,
    normalize_choice,
)


SCRIPT = Path(__file__).with_name("garden_advice.py")


class GardenAdviceFunctionTests(unittest.TestCase):
    def test_normalize_choice_ignores_case_and_whitespace(self):
        self.assertEqual(normalize_choice(" SUMMER "), "summer")

    def test_generate_advice_combines_dictionary_values(self):
        self.assertEqual(
            generate_advice("winter", "vegetable"),
            (
                "Protect your plants from frost with covers.\n"
                "Keep an eye out for pests!"
            ),
        )

    def test_validation_reports_all_unsupported_values(self):
        self.assertEqual(
            get_validation_errors("spring", "tree"),
            [
                "Unsupported weather: spring. Choose summer or winter.",
                (
                    "Unsupported plant type: tree. "
                    "Choose flower or vegetable."
                ),
            ],
        )


class GardenAdviceCLITests(unittest.TestCase):
    def run_app(self, weather, plant_type):
        return subprocess.run(
            [sys.executable, str(SCRIPT)],
            input=f"{weather}\n{plant_type}\n",
            capture_output=True,
            text=True,
            check=False,
        )

    def test_supported_input_is_normalized(self):
        result = self.run_app(" SUMMER ", " FLOWER ")

        self.assertEqual(result.returncode, 0)
        self.assertIn(
            "Water your plants regularly and provide some shade.",
            result.stdout,
        )
        self.assertIn("Use fertiliser to encourage blooms.", result.stdout)

    def test_winter_vegetable_advice(self):
        result = self.run_app("winter", "vegetable")

        self.assertEqual(result.returncode, 0)
        self.assertIn("Protect your plants from frost with covers.", result.stdout)
        self.assertIn("Keep an eye out for pests!", result.stdout)

    def test_unsupported_weather_is_rejected(self):
        result = self.run_app("spring", "flower")

        self.assertEqual(result.returncode, 1)
        self.assertIn("Unsupported weather: spring.", result.stdout)

    def test_unsupported_plant_type_is_rejected(self):
        result = self.run_app("summer", "tree")

        self.assertEqual(result.returncode, 1)
        self.assertIn("Unsupported plant type: tree.", result.stdout)


if __name__ == "__main__":
    unittest.main()
