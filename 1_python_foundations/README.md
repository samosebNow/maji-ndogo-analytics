
# Maji Ndogo Agricultural Digital Twin: Core Python & Path-Planning Case Study

A Python learning project exploring how farm operations can be represented through data, operational logic, and tractor traversal paths.

## Project Overview

Using a fictional agricultural setting in Maji Ndogo, this project progresses through three stages:

1. **Farm Harvest Management** — Calculate harvest totals, expenses, revenue, and profit; clean crop names; and organize field records.
2. **Building the Digital Twin** — Represent farm operations through planting logic, fuel and fleet information, crop plans, and harvest records.
3. **Tractor Traversal** — Generate field traversal coordinates, alternate movement direction between rows, summarize field dimensions, and log trips.

The project demonstrates foundational Python programming. It is an educational implementation, not a deployed or production-ready farm-management system.

## Tech Stack

- **Programming Language:** Python
- **Notebook Environment:** Marimo
- **Code Editor:** Visual Studio Code (VS Code)
- **Python Concepts:** Functions, loops, conditionals, comprehensions, and built-in data structures

## Project Workflow

1. **Farm Data:** Harvest information, basic calculations, and structured farm records.
2. **Operational Logic:** Planting rules, fuel-status checks, crop management, and harvest records.
3. **Path Planning:** Tractor traversal coordinates, alternating-direction movement, and trip summaries.

## Selected Work

### 1. Farm Harvest Management

The first stage applies Python functions to sample wheat and potato field data. It includes calculations for total harvest, expenses, revenue, profit, and profit margin, alongside functions for organizing and retrieving field records.

**Sample results from two test fields:**

- Total harvest: 5,650 kg
- Revenue: $9,140
- Profit: $5,420

These figures describe the sample fields only; they are not estimates for all farms in the fictional region.

![Sample farm financial summary](images/Farm_financial_summary.png)

### 2. Building the Digital Twin

The second stage adds operational logic, including:

- Fuel-status checks
- Planting simulation
- Fleet horsepower calculations
- Crop-plan comparisons
- Revenue calculations by crop
- Harvest-record creation and updates

![Planting simulation](images/planting_simulation.png)

![Harvest registry](images/harvest_registry.png)

### 3. Tractor Traversal

The third stage focuses on generating tractor movement coordinates across a field.

It includes:

- Standard left-to-right traversal
- List reversal
- Alternating-direction (boustrophedon) traversal
- Handling fields with different row widths
- Field dimension summaries
- Flexible function arguments using `*args` and `**kwargs`
- Trip logging

![Alternating tractor traversal](images/alternating-tractor-traversal.png)

## Skills Demonstrated

- Python functions and reusable logic
- Lists, tuples, sets, and dictionaries
- Loops, conditionals, and comprehensions
- String handling and basic data cleaning
- Nested data structures
- Default arguments, `*args`, and `**kwargs`
- Coordinate-based traversal
- Basic financial calculations
- Modular programming and problem-solving

## Repository Contents

This repository contains the README and selected screenshots from the project. The original notebooks are not included.

```text
.
├── README.md
└── images/
    ├── farm-financial-summary.png
    ├── planting-simulation.png
    ├── harvest-registry.png
    └── tractor-traversal.png
```

The screenshots provide visual examples of selected functions and their outputs. They are not a substitute for executable notebooks or a complete test suite.

## Scope and Limitations

### Scope

- Agricultural harvest and financial calculations.
- Farm data organization using Python data structures.
- Operational logic for planting, fuel status, and crop management.
- Tractor path generation using standard and boustrophedon traversal.

### Limitations

- **Fictional scenario:** Uses simulated agricultural data rather than live farm data.
- **No hardware integration:** Does not control physical tractors, sensors, or other agricultural equipment.
- **No database integration:** Uses in-memory Python data structures instead of a database.
- **No external data pipelines:** Does not implement automated data collection or integration with external systems.
- **No deployment:** This is an educational Python implementation, not a deployed farm-management application.
- **Limited validation:** Demonstrates selected functions and outputs rather than a comprehensive automated testing framework.

