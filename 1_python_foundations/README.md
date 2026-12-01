# Maji Ndogo Agricultural Digital Twin: Core Python & Path-Planning Case Study

A three-stage engineering progression built in **Marimo** and **Python**, translating field harvest logs, fleet and soil-grid logic, and boustrophedon tractor traversal into modular, testable functions for the Maji Ndogo agricultural initiative.

---

## Executive Summary (For Hiring Managers & Recruiters)

* **Problem:** Early agricultural operations in Maji Ndogo (modeled around ~5,654 smallholder farms across highlands, river plains, and dry plateaus) faced fragmented harvest reporting, unmonitored equipment/field states, and inefficient single-direction tractor passes that wasted time and fuel.
* **Solution:** Built a progressive three-part Python codebase using pure standard-library constructs—progressing from **season financial & data-structure modeling** (`notebook.py`), to **state checks, grid/fleet logic, and harvest registries** (`notebook_2.py`), to **modular path-planning and variable-argument telemetry** (`notebook_3.py`).
* **Key Technical Capabilities Demonstrated:**
  * Clean numeric, string, and currency/percentage formatting without external dependencies.
  * Control flow (`if/elif/else`, `for`, `while` with obstacle termination), list/dict comprehensions, set algebra, and nested dictionaries.
  * Function decomposition, default arguments, tuple unpacking, `*args`, `**kwargs`, input validation, and docstrings in Marimo notebooks.

---

## Architecture & Progression

| Stage | Notebook | Core Focus | Key Functions Implemented |
| :--- | :--- | :--- | :--- |
| **1. Season Records** | `notebook.py` | Arithmetic, string cleaning, formatting, and core data structures (`list`, `tuple`, `set`, `dict`) | `calculate_total_harvest`, `calculate_total_expenses`, `calculate_revenue`, `calculate_profit`, `clean_crop_name`, `format_season_summary`, `analyze_field_harvests`, `create_field_record`, `count_unique_crops`, `lookup_field_harvest` |
| **2. Digital Twin Logic** | `notebook_2.py` | Conditionals, nested & `while` loops, comprehensions, sets, and nested harvest dictionaries | `fuel_status`, `count_planted_cells`, `drive_and_plant`, `total_horsepower`, `low_fuel_models`, `revenue_by_crop`, `compare_crop_plans`, `record_harvest` |
| **3. Tractor Traversal** | `notebook_3.py` | Modular helper composition, default parameters, multi-value returns, `*args`, and `**kwargs` | `tractor_movement_standard`, `reverse_list`, `tractor_movement_realistic`, `field_summary`, `total_fuel_used`, `log_trip` |

---

## Stage-by-Stage Walkthrough

### Stage 1: Farm Harvest Management (`notebook.py`)
Established reliable season accounting from raw wheat (`2,050 kg` at `$2.00/kg`) and potato (`3,600 kg` at `$1.40/kg`) figures against seed (`$650`) and labour (`$3,070`) costs:
* **Financial & Margin Reporting:** Computed `$9,140.00` total revenue, `$3,720.00` expenses, `$5,420.00` net profit, and a `59.3%` profit margin formatted into a multi-line finance summary.
* **Data Hygiene & Collection Views:** Normalized raw crop labels (`"  WhEaT  "` → `"wheat"`) and represented harvest records across lists, tuples, sets, and dictionaries.

![Stage 1 Season Summary and Data Structures](screenshots/01_season_summary.png)

### Stage 2: Building the Digital Twin (`notebook_2.py`)
Added operational state evaluation and automated field/fleet reasoning:
* **Spatial & Obstacle Logic:** Counted planted grid cells (`1` vs. `0`) via nested loops and simulated row planting (`drive_and_plant`) that halts immediately when encountering obstacle `-1` (such as a rusted irrigation pipe).
* **Fleet & Regional Tracking:** Aggregated fleet horsepower, filtered low-capacity machines via list comprehension, computed per-crop revenue via dictionary comprehension, compared farm crop plans via set operations, and accumulated multi-crop harvests inside a nested `{farm_id: {crop: kg}}` registry.

![Stage 2 Grid Traversal and Harvest Registry](screenshots/02_digital_twin_logic.png)

### Stage 3: Tractor Traversal (`notebook_3.py`)
Solved inefficient back-and-forth strip driving by implementing alternating **boustrophedon** sweeps across rectangular and irregular soil grids:
* **Composable Path Planning:** Implemented `tractor_movement_standard` for row-by-row traversal and `reverse_list` as a reusable helper called inside `tractor_movement_realistic` (`start_direction='right'` or `'left'`), alternating odd/even row directions cleanly.
* **Flexible Telemetry & Dispatch APIs:** Built `field_summary` to return row count, total cell count, and rectangularity status, alongside `total_fuel_used(*segment_costs)` and `log_trip(tractor_id, **details)` for variable-length operational logging.

![Stage 3 Boustrophedon Sweep and Modular Functions](screenshots/03_tractor_traversal.png)

---

## Engineering Decisions & Trade-Offs

* **Pure Python Standard Library First:** Intentionally avoided external dataframes or pathfinding libraries in early stages so core logic, indexing, and data-structure trade-offs remain transparent and auditable.
* **Helper Composition Over Monolithic Loops:** Separating `reverse_list` from `tractor_movement_realistic` makes direction reversal easy to test and reuse without duplicating row-inversion logic.
* **Flexible Telemetry Signatures:** Using `*args` for additive segment fuel costs and `**kwargs` for trip metadata allows field logs to evolve as new sensors are added without breaking existing callers.

---

## Repository Structure

```text
├── notebook.py          # Stage 1: Harvest accounting, formatting, and core data structures
├── notebook_2.py        # Stage 2: Conditionals, loops, comprehensions, sets, and nested dicts
├── notebook_3.py        # Stage 3: Boustrophedon traversal, modular helpers, *args, and **kwargs
├── README.md            # Project case study
└── screenshots/         # Visual proof of Marimo cells, test outputs, and readiness checks
```

## How to Run

1. Install dependencies (`marimo`) in your Python environment.
2. Launch any notebook interactively or run as a script:
   ```bash
   marimo edit notebook.py
   marimo edit notebook_2.py
   marimo edit notebook_3.py
   ```
