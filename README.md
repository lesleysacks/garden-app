# Garden Advice

This repository demonstrates a GitHub issue, branch, and pull request workflow
using a small command-line gardening advice application.

## Run the application

Use Python 3:

```bash
python garden_advice.py
```

Enter one of the supported weather values (`summer` or `winter`) and one of
the supported plant types (`flower` or `vegetable`) when prompted. Input is
case-insensitive and surrounding whitespace is ignored.

Run the automated tests with:

```bash
python -m unittest -v
```

## Completed improvements

1. Replace the hardcoded plant and weather values with validated user input.
2. Refactor advice generation into documented functions backed by clear data
   structures.
