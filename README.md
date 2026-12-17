# Customer Shopping Behavior — Exploratory Data Analysis

![Customer Shopping Behavior Analysis](portfolio-images/01-shopping-eda-cover.jpg)

A reproducible portfolio demonstration exploring **simulated** retail shopping transactions in 2025. The fictional case uses GHS for illustration and does not describe any real customer, retailer or client engagement.

## Business questions
- Which product categories contribute most to net sales, and how does this compare with transaction volume?
- How do monthly sales and order volumes vary?
- What are the distribution of order values, channel mix and repeat purchasing patterns?
- How do discounted and full-price orders compare descriptively?

## Snapshot
| Metric | Result |
|---|---:|
| Raw rows | 3,060 |
| Valid transactions | 2,988 |
| Distinct observed customers | 691 |
| Simulated net sales | GHS 492,969.57 |
| Mean net order value | GHS 164.98 |
| Median net order value | GHS 92.93 |

Electronics contributes 41.35% of simulated sales despite 457 transactions. Groceries has the greatest transaction volume (963). December has the highest simulated monthly sales (GHS 59,199.01). These patterns are partly embedded in the generation rules; they are **not** evidence about a real retail market.

## Reproduce locally

Python 3.10+ recommended. From the extracted project directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/generate_data.py
python src/analysis.py
python -m unittest discover -s tests -v
jupyter notebook notebooks/customer_shopping_eda.ipynb
```

In Jupyter, choose **Restart Kernel and Run All Cells**. The notebook detects the project directory when launched from the root or notebooks folder.

## Repository structure
- `data/` — raw synthetic CSV and field definitions
- `src/` — deterministic generator, cleaning, aggregation and visualization functions
- `notebooks/` — step-by-step EDA notebook with saved outputs
- `outputs/` — verified metric tables, figures and business summary
- `tests/` — cleaning and reconciliation tests
- `portfolio-images/` — Fiverr-ready JPEGs

## Methods and limitations
One row is a single-category transaction, not a multi-item basket. Net sales = quantity × unit price × (1 − discount rate), rounded to cents. This excludes taxes, returns, shipping, costs and profit. Exact duplicate rows are removed. Conflicting IDs fail validation. Invalid records are excluded; missing channels are retained as Unknown. No high-value order was discarded simply for being large.

Repeat customer rate counts customers with 2+ transactions among customers observed in 2025; it is not a retention or churn estimate. Channel and discount comparisons are descriptive, not causal. Synthetic price levels, category probabilities, calendar weights and independent customer assignments shape the results. Do not generalize or treat this as a real client project.

## Validation
Seven unit tests cover schema, duplicates, conflicting IDs, reproducibility, valid keys, calculation and roll-up checks. All seven automated tests passed locally on macOS using Python 3.12.8. The analytical results were reproduced successfully, and the complete Jupyter Notebook executed without errors.

## Attribution
AI-assisted portfolio demonstration prepared for Emmanuel Robertson. Review and understand the notebook before publishing or describing the work to clients. No external dataset or personal information is used.
