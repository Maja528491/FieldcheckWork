# Fieldcheck: an ad hoc Analysis!

This is the starting material for Lab 1. It contains one Python script and
synthetic CSV data. You will develop this script into a structured, tested,
documented Python package during the workshop.

Copy this folder to `fieldcheck-work`, beside the `course-2026` materials folder.
Open a terminal in your copy and try:

```sh
python analysis.py
```

Use `python3` if that is your Python 3 launcher. The script uses only Python's
standard library. No package installation or project environment is needed yet.
It reads `data/tiny.csv` and writes `report.json` in the current directory.

Read the course's `docs/EXERCISE.md` for the data rules and worked answer, then
follow Lab 1 in `docs/WORKBOOK.md`. Keep the CSV inputs unchanged. Record what
happens when you run the script and the issues you find while reading it.
Look beyond numerical correctness: can you understand, reuse, test,
or run this program on another input? Do not repair it during Lab 1.

The later labs introduce functions, package structure, uv, Git, tests,
documentation, automation, and delivery. Their scaffolds are in the course
materials; they are not part of this starting script.

All data are synthetic. Do not publish this teaching project.

==========================================================================

Discontinued legacy scripts are kept in ./archive folder


# Scientific Application. Yeahy, sounds sciency.
- How to apply the code to generate Output. This is not difficult.

To run the ndvi calculation and obtain summary values on data stored in an applicable csv file and store the output as .json file, run
uv run --locked fieldcheck <input_path>/<input_name>.csv --output <output_path>/<output_name>.json

# TRACE
trace project with uv run --locked python examples/environment_info.py

# Tests

test runs via

uv run --locked python examples/compare_baseline.py
uv run --locked pytest -q
uv run --locked fieldcheck data/tiny.csv --output reports/baseline.json

# Known defects affecting the calculation. Short Version. Some defects may concern Software Architecture.


Applicability queries / measurement range checks not properly implemented

Here there can be more clarifications on what known defects there are

