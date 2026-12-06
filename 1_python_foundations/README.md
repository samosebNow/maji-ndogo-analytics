# Maji Ndogo Agricultural Digital Twin: Core Python & Path-Planning Case Study

A Python learning project exploring how farm operations can be represented through data, operational logic, and tractor traversal paths.

## Project Overview

Using a fictional agricultural setting in Maji Ndogo, this project progresses through three stages:

1. **Farm Harvest Management** — calculate harvest totals, expenses, revenue, and profit; clean crop names; and organize field records.
2. **Building the Digital Twin** — represent farm operations through planting logic, fuel and fleet information, crop plans, and harvest records.
3. **Tractor Traversal** — generate field traversal coordinates, alternate movement direction between rows, summarize field dimensions, and log trips.

The project demonstrates foundational Python programming. It is an educational implementation, not a deployed or production-ready farm-management system.

## Tech Stack

- **Programming Language:** Python
- **Notebook Environment:** Marimo
- **Code Editor:** Visual Studio Code (VS Code)
- **Python Concepts:** Functions, loops, conditionals, comprehensions, and built-in data structures

## Project Workflow

Farm and harvest information  
↓  
Basic calculations and structured records  
↓  
Operational rules and harvest registry  
↓  
Tractor traversal paths and trip summaries

## Selected Work

### 1. Farm Harvest Management

The first stage applies Python functions to sample wheat and potato field data. It includes calculations for total harvest, expenses, revenue, profit, and profit margin, alongside functions for organizing and retrieving field records.

**Sample results from two test fields:** 5,650 kg total harvest, $9,140 revenue, and $5,420 profit. These figures describe the sample fields only; they are not estimates for all farms in the fictional region.

![Sample farm financial summary](images/farm-financial-summary.png)

### 2. Building the Digital Twin

The second stage adds operational logic, including planting simulation, fuel-status checks, fleet summaries, crop-plan comparisons, revenue calculations, and harvest-record updates.

![Planting simulation](images/planting-simulation.png)

![Harvest registry](images/harvest-registry.png)

### 3. Tractor Traversal

The third stage generates tractor movement coordinates using standard and alternating-direction traversal. It also includes list reversal, field summaries, variable-argument fuel totals, and trip logging.

![Alternating tractor traversal](images/tractor-traversal.png)

## Skills Demonstrated

- Python functions and reusable logic
- Lists, tuples, sets, and dictionaries
- Loops, conditionals, and comprehensions
- String handling and basic data cleaning
- Nested data structures
- Default arguments, `*args`, and `**kwargs`
- Coordinate-based traversal
- Basic financial calculations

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

## Project Scope and Limitations

This project demonstrates foundational Python programming concepts through a fictional farm-operations scenario. It focuses on building reusable functions for farm calculations, operational logic, data organization, and tractor traversal.

### Scope

- Performing basic agricultural harvest and financial calculations.
- Organizing farm and harvest information using Python data structures.
- Implementing operational rules for planting, fuel status, and crop management.
- Generating tractor traversal coordinates using standard and boustrophedon patterns.
- Practicing modular programming through reusable functions and flexible arguments.

### Limitations

- **Fictional scenario:** The project uses a simulated agricultural environment rather than live farm data.
- **No hardware integration:** Tractor movement is represented through coordinate sequences; no physical tractor or agricultural equipment is controlled.
- **No database integration:** Records are managed using Python's built-in data structures rather than a database.
- **No external data pipelines:** The project does not implement automated data collection or integration with external systems.
- **No deployment:** The project is an educational Python implementation, not a deployed farm-management application.
- **Limited validation:** The examples demonstrate selected functions and outputs rather than a comprehensive automated testing framework.
