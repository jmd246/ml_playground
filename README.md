# ML Playground

A Python playground for loading, inspecting, and experimenting with machine-learning datasets. The project currently includes a pandas-based CSV/Excel data loader and an example workflow using the Ames Housing dataset.

## Features

- Load CSV files in chunks and combine them into a pandas `DataFrame`
- Load `.xls` files with `xlrd`
- Inspect dataset shape, column metadata, summary statistics, and missing values
- Separate a target variable (`SalePrice`) from feature columns
- Include the Ames Housing dataset and a sample CSV output for local experiments

## Requirements

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/) (recommended)
- A Unix-like shell for the included scripts

## Installation

Clone the repository:

```bash
git clone https://github.com/jmd246/ml_playground.git
cd ml_playground
```

Create the environment and install dependencies:

```bash
uv sync
```

## Usage

Run the dataset-inspection example:

```bash
uv run python src/main.py
```

This loads `resources/AmesHousing.xls`, prints the dataset shape and summary information, and prepares `X` and `y` variables for experimentation:

- `y` contains `SalePrice`
- `X` contains the remaining features except `PID`, `Order`, and `SalePrice`

If you already have a virtual environment, the shell wrapper also works:

```bash
./main.sh
```

The wrapper activates `.venv` or `venv`, if present, before running `src/main.py`.

## Loading Other Data

Use `HouseData` from `src/data.py` to load a CSV or Excel file:

```python
from data import HouseData

# Load an Ames Housing CSV
house_data = HouseData("resources/house_data.csv").get_data()

# Load an Excel workbook
house_data = HouseData("resources/AmesHousing.xls").get_data()

print(house_data.head())
```

CSV files are read in chunks and then combined. Only `.csv` and `.xls` file extensions are accepted.

## Tests

Run the test script:

```bash
./test.sh
```

The script uses pytest when it is installed and otherwise falls back to Python's `unittest` discovery.

## Project Structure

```text
.
├── main.sh                 # Activates a virtual environment and runs the example
├── test.sh                 # Runs pytest or unittest discovery
├── pyproject.toml          # Package and dependency configuration
├── uv.lock                 # Locked Python dependencies
├── src/
│   ├── main.py             # Dataset-inspection example
│   ├── data.py             # CSV and Excel data-loading wrapper
│   └── ml_playground/      # Package entry point
└── resources/
    ├── AmesHousing.xls     # Ames Housing dataset
    └── house_data.csv      # Large housing dataset
```

## Dependencies

- pandas
- numpy
- matplotlib
- scikit-learn
- tabulate
- xlrd
- ruff (development)

## Contributing

Contributions are welcome. Please keep experiments reproducible, add focused tests for new behavior, and run Ruff before submitting changes:

```bash
uv run ruff check .
```

## License

No license has been specified for this project.
