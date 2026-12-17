# Consumer Product Ratings & Market Analytics
**Reese (Reezy) Hudson** | Python · Retail analytics · Statistical analysis

## Executive summary
This project analyzes 2,577 ramen product review records to demonstrate reproducible product assortment analysis, brand benchmarking, geographic segmentation, and data quality auditing. It extends an undergraduate DATA science Module 7 visualization lab at the University of Tennessee, Knoxville (Spring 2026). The original lab used histograms, lollipop charts, stacked bars, scatterplots, and heatmaps; the revised implementation adds validated data processing, uncertainty estimates, statistical comparisons, and automated tests.

## Business question
How do recorded product ratings and assortment representation differ across brands, country classifications, and packaging formats? The analysis illustrates methods transferable to product information management and retail analytics without claiming actual sales, market share, or population-wide consumer preferences.

## Key results
| Metric | Result |
|---|---:|
| Reviews | 2,577 |
| Brands / countries | 355 / 38 |
| Distinct brand–variety pairs (trimmed) | 2,516 |
| Mean / median stars | 3.655 / 3.75 |
| Highest mean eligible brand | MyKuali, 4.948 |
| Highest mean eligible country | Malaysia, 4.154 |
| Mean excluding exact duplicates | 3.653 |
| Adjusted categorical model R² | 0.159 (adjusted R²) |

Eligibility requires at least 20 reviews. Rankings are descriptive, not evidence of superior products in the wider market.

## Statistical findings
| Group | Eligible groups | Kruskal–Wallis H | p-value | Epsilon-squared |
|---|---:|---:|---:|---:|
| Brand | 23 | 174.77 | 9.05e-26 | 0.1205 |
| Country | 18 | 314.50 | 1.13e-56 | 0.1217 |
| Packaging | 4 | 18.73 | 0.000312 | 0.0061 |

Packaging shows a much smaller rank-based association than brand or country within their respective eligible subsets. The comparisons use different subsets and should not be interpreted as causal effects. The categorical OLS model has in-sample R² of 0.174; it is not a validated prediction model.

## Visual analysis

### rating distribution
![rating distribution](visualizations/rating_distribution.png)

### brand benchmarks
![brand benchmarks](visualizations/brand_benchmarks.png)

### country benchmarks
![country benchmarks](visualizations/country_benchmarks.png)

### assortment
![assortment](visualizations/assortment.png)

### packaging
![packaging](visualizations/packaging.png)

### composition
![composition](visualizations/composition.png)

### heatmap
![heatmap](visualizations/heatmap.png)

### assortment rating
![assortment rating](visualizations/assortment_rating.png)

### style variability
![style variability](visualizations/style_variability.png)

## Reproduce locally
Requires Python 3.10+ and the original course CSV (not redistributed). See [data acquisition](data/README.md).

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python analysis.py
python -m pytest -q
```
Use `python analysis.py --data /path/to/file.csv --minimum 20` to change the input or threshold. The pipeline generates benchmark tables, assortment counts, validated records, model coefficients, and results JSON under `output/`, plus nine charts under `visualizations/`.

## Repository guide
- `analysis.py`: validation, analysis, visualization, and export pipeline.
- `notebooks/`: interactive entry point to the same pipeline.
- `docs/`: [dictionary](docs/data_dictionary.md), [methodology](docs/methodology.md), [quality audit](docs/data_quality.md), and [results](docs/results.json).
- `tests/`: automated checks.

## Limitations and attribution
Original work: Reese (Reezy) Hudson, UT Knoxville undergraduate Module 7 lab. Revised implementation expands the original coursework. Dataset provenance and license are unverified; raw data is excluded. Review records may be dependent and nonrepresentative; category meanings and unique product identities are unverified. Nominal intervals and unadjusted tests are exploratory. No genuine dates, sales, prices, or exposure measures are present. The original artificial year analysis is intentionally omitted.
