# The KZT 10,000 delivery threshold on Kaspi.kz

Data Analytics · Project 2 · Task 2

Start with [the one-page memo](memo.pdf). The project models whether the published Kaspi Delivery tariff increases the risk of low or negative contribution margin for merchants selling items near KZT 10,000. It focuses on city and nationwide shipments below 5 kg in two product categories: clothing and food.

## The process and the bottleneck

**Merchant sets price → Customer places order → Kaspi selects delivery tariff → Order is fulfilled → Delivery fee is charged → Merchant calculates contribution margin.**

The bottleneck is the tariff selection step. For lightweight nationwide orders, moving from KZT 9,999 to KZT 10,000 raises the delivery fee from KZT 799.14 to KZT 1,299.14 before VAT. That is KZT 500 more in delivery cost for KZT 1 more in order value, before the small change in sales commission. For a city delivery, the step is KZT 400. The comparison is within the 2026 tariff schedule.

Three sources of margin exposure:

1. **Delivery fee design.** The order crosses into a new price tier, where route and parcel weight determine the fee. This is the direct mechanism we test.
2. **Other marketplace charges.** Commission varies by product category and reduces the amount available to absorb the delivery fee.
3. **Merchant operating costs.** Higher procurement or packaging costs leave less margin before delivery charges.

## Public evidence

| Source | What it supports |
|---|---|
| [Kaspi Delivery tariff schedule, effective January 1, 2026](https://guide.kaspi.kz/cdn/content/pay/product/documents/Magazin/stoimost-servisa-kaspi-dostavka-s-1-1-2026.pdf?ri=c83b8b14-612d-4aab-908c-44648aa9eb51) | Exact fee bands and the KZT 10,000 threshold |
| [Invoices.kz delivery guide](https://invoices.kz/guides/tarify-dostavki-kaspi-magazin) | Independent explanation of the fee bands and seller billing |
| [Quanta’s marketplace fee guide](https://quantaapp.kz/blog/komissiya-kaspi-dlya-prodavcov) | Third-party summary of how delivery and commission enter seller costs, including rates by category |
| [Kaspi Marketplace commission guide](https://guide.kaspi.kz/partner/ru/shop/conditions/q1344) | Official rules on category commissions and the link to the full tariff schedule |
| [Kaspi FY 2025 financial results, page 12](https://ir.kaspi.kz/media/4Q__FY_2025_Financial_Results_.pdf#page=12) | Business context on Marketplace delivery and other value-added services |

Sources were accessed December 3, 2026. Third-party guides explain the published rules. They do not provide observed merchant margins.

## Files

| File | Purpose |
|---|---|
| [memo.pdf](memo.pdf) | One-page management memo |
| [data_note.pdf](data_note.pdf) | One-page summary of sources, methods, assumptions and limitations |
| [data_raw.csv](data_raw.csv), [data_clean.csv](data_clean.csv) | Simulated order inputs and transformed records containing the published fee rules |
| [DATA_DICTIONARY.md](DATA_DICTIONARY.md) | Definitions, types, units, valid ranges and missing-value handling |
| [RESULTS.md](RESULTS.md) | Hypotheses, test statistics, sensitivity checks and a price illustration |
| [analysis.ipynb](analysis.ipynb) | Notebook with runnable preparation, tests, and sensitivity checks |
| [prepare_data.py](prepare_data.py), [analyze.py](analyze.py) | Reproducible data preparation and analysis |

## Reproduce the analysis

Use Python 3.10 or later. Run the following commands from the repository folder.

```bash
python -m pip install numpy scipy
python prepare_data.py
python analyze.py
```

The preparation script regenerates both CSVs with a fixed seed. The analysis script regenerates RESULTS.md. For an interactive run, open analysis.ipynb from the project folder in a Python notebook environment. The 1,600 orders and costs are simulated. The project cannot measure actual seller losses, changes in demand, or the impact of the move from 2025 to 2026 tariffs.

## Decision and validation

Kaspi could give merchants a fee and margin preview near the threshold, using costs entered by the merchant. A pilot could assign participating merchants to the preview or current workflow for four weeks. Track contribution margin per eligible order, the share of fulfilled orders with negative margin, and conversion. Randomize by merchant to keep one seller's orders in one group. The route loss-rate gap reverses in the narrowest price window, so the pilot should review results by price band. Merchants would need their own selling price, product cost, packaging, commission, delivery and VAT records to validate the model.

Kaspi’s [order API documentation](https://guide.kaspi.kz/partner/ru/shop/api/general/q3193) describes access through an authenticated merchant account. A validation study would need seller-authorized order records joined with product costs from merchant accounting. Keep customer identifiers and financial records out of the public repository.
