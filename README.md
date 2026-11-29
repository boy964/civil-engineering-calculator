# Civil Engineering Calculator

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Engineering](https://img.shields.io/badge/Engineering-Civil-orange)
![License](https://img.shields.io/badge/License-MIT-green)
![Tests](https://github.com/boy964/civil-engineering-calculator/actions/workflows/tests.yml/badge.svg)

## Overview

A Python-based engineering calculator designed
for construction quantity estimation, basic
structural analysis and engineering computations.

This project combines Civil Engineering principles
with software development and automated testing.

## Features

- Concrete volume estimation
- Reinforcement steel weight calculation
- Beam self-weight calculation
- Shear force calculation
- Bending moment calculation
- Brick quantity estimation
- Compressive stress calculation
- Excavation volume estimation
- Support reaction calculation
- Maximum beam deflection
- Automated unit testing

## Engineering Formulas

| Calculation | Formula |
|---|---|
| Concrete Volume | L × B × D |
| Steel Weight | (d²/162) × L |
| Beam Self Weight | B × D × 25 |
| Maximum Shear Force | wL/2 |
| Maximum Bending Moment | wL²/8 |
| Compressive Stress | P/A |
| Maximum Deflection | 5wL⁴/384EI |

## Structural Analysis

The structural analysis module supports:

- Simply supported beams
- Uniformly distributed loads (UDL)
- Point load support reactions
- Shear force distribution
- Bending moment distribution
- Maximum deflection under UDL

## Example Calculation

For a simply supported beam:

- Span: 6 m
- UDL: 10 kN/m
- Reaction A: 30 kN
- Reaction B: 30 kN
- Maximum Shear Force: 30 kN
- Maximum Bending Moment: 45 kNm

## Project Structure

    civil-engineering-calculator/
    ├── calculator.py
    ├── structural_analysis.py
    ├── test_calculator.py
    ├── README.md
    └── LICENSE

## Technologies

- Python
- Unittest
- Git and GitHub
- GitHub Actions (planned)
- Civil Engineering Mathematics

## Run the Calculator

    python calculator.py

## Run Structural Analysis

    python structural_analysis.py

## Run Automated Tests

    python -m unittest discover -v

## Engineering Assumptions

- Beam formulas assume simple supports.
- UDL acts over the entire beam span.
- Concrete unit weight is 25 kN/m³.
- Steel diameter is expressed in mm.
- Brick estimation assumes 500 bricks per m³.
- Deflection requires consistent units.
- Deflection assumes constant flexural rigidity.

## Future Improvements

- Graphical SFD and BMD visualization
- Interactive engineering dashboard
- RCC design calculations
- Construction cost estimation
- Engineering report generation

## Author

GitHub: [boy964](https://github.com/boy964)

B.Tech Civil Engineering Student at NIT Sikkim
with interests in Software Development,
Artificial Intelligence and Structural Engineering.

## Disclaimer

This project is intended for educational purposes.
It is not certified for professional structural
design or construction decisions.

## License

MIT License.
