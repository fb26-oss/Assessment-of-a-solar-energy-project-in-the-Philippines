# Sikat Solar: Project Assessment of a 50 MWp Solar PV Plant in Nueva Ecija, Philippines

> **Pre-feasibility assessment: technical, financial, economic, environmental and risk analysis**
> Author: Frédéric Bomba,  · January 2026
> Status: illustrative case study. *Sikat Solar* is a hypothetical project; all inputs are public benchmarks documented in [`data/assumptions.csv`](data/assumptions.csv).

---

## Executive summary

| Indicator | Value |
|---|---|
| Installed capacity | **50 MWp DC / 40 MWac**, ground-mounted, single site in Central Luzon |
| Year-1 net generation (P50) | **68.9 GWh**, about 28,700 households at 200 kWh/month |
| Total capex | **PHP 1.76 billion (USD 27.5 M)**, USD 0.55/Wp |
| Route to market | 20-year Green Energy Auction (GEA) contract, then merchant (WESM) |
| Assumed bid tariff | **PHP 4.20/kWh**, below the GEA-4 ground-mount cap of PHP 4.4832/kWh |
| LCOE | **PHP 4.14/kWh (USD 65/MWh)** |
| Project IRR / Equity IRR | **9.9% / 10.7%** (hurdles: WACC 10.2%, cost of equity 14%) |
| Equity NPV @ 14% | **PHP −145 M** |
| Break-even tariff (equity NPV = 0) | **PHP 4.52/kWh**, above the GEA-4 cap |
| Debt (sculpted at 1.30x DSCR) | PHP 1.20 B, 68% gearing, 15 years at 9.5% |
| Economic IRR / ENPV @ 10% | **18.0% / PHP +1.10 B** (incl. carbon at USD 40/t) |
| CO₂ avoided | **47,100 t/yr**, 1.11 Mt over 25 years |
| Monte Carlo (5,000 runs) | P50 equity IRR 7.2%; P(equity NPV > 0) = 2% |

**Verdict: economically strong, financially marginal. Conditional GO.**

The project creates clear value for the Philippines: an 18% economic IRR, cheap daytime power, and about 1.1 Mt of CO₂ avoided. On commercial terms, however, a PHP 4.20/kWh bid financed with PHP bank debt at 9.5% does not reach a 14% equity return. The break-even tariff (PHP 4.52/kWh) sits above the GEA-4 ceiling, and peso depreciation and high local rates push the risks to the downside.

The project becomes bankable under the **recommended structure**:
1. blended DFI or green-bond debt at about 7.5% over 18 years;
2. an EPC price locked at USD 0.53/Wp or less, hedged in PHP at notice to proceed;
3. a bid near PHP 4.40/kWh.

Under that structure, **equity IRR rises to 18.2%, equity NPV is PHP +141 M, and minimum DSCR is 1.72x** (scenario 9 below).

---

## 1. Context

- **Policy target.** The Philippine Energy Plan aims for 35% renewables in the generation mix by 2030 and 50% by 2040. Renewables were about 25% of generation in 2025.
- **Market growth.** Solar capacity reached about 3.9 GW at end-2025, after about 899 MW was added during that year.
- **Procurement.** The Green Energy Auction (GEA) is now the main route to market. GEA-4 (2025) awarded about 4.2 GW of ground-mounted solar. The ERC reserve price for ground-mounted solar in GEA-4 was PHP 4.4832/kWh. In GEA-2, the lowest winning solar bid was PHP 3.595/kWh.
- **Macro conditions (Dec 2026).** The peso is near record lows at about PHP 64/USD, and headline inflation is about 7%. Both raise USD-denominated capex and the local cost of debt. These are the main reasons the base case falls short of the equity hurdle.
- **Incentives.** Under the Renewable Energy Act (RA 9513), the project gets a 7-year income tax holiday, then 10% CIT. It also benefits from duty-free equipment imports, a 1.5% realty-tax cap, and zero-rated VAT.

## 2. Project description

| Item | Specification |
|---|---|
| Site | Agricultural flatland, Nueva Ecija (about 60 ha, leased) |
| Modules / structures | Tier-1 bifacial mono, fixed tilt about 13° south |
| DC/AC ratio | 1.25 |
| Grid connection | 69 kV line to the nearest NGCP/DU substation |
| Construction | 14 months, with civil works in the dry season (Nov–May) |
| Operating life | 25 years |

### Energy resource and yield
Central Luzon's average global horizontal irradiance (GHI) is about 4.7 kWh/m²/day. It peaks at about 6 kWh/m²/day in April–May and falls to about 3.7 kWh/m²/day in December. Using a performance ratio of 0.80 plus a tilt gain gives a **specific yield of 1,420 kWh/kWp/yr (P50)**. Net yield allows for 99% availability, 2% curtailment and 0.5%/yr degradation. P90 is set 7% below P50.

![Monthly generation](figures/01_monthly_generation.png)

## 3. Investment cost

![Capex breakdown](figures/07_capex_breakdown.png)

Full breakdown: [`data/capex_breakdown.csv`](data/capex_breakdown.csv).

Opex in year 1 is about PHP 64 M. It covers O&M at USD 9/kWp, insurance at 0.4% of capex, land lease and realty tax, escalating at 4%/yr. A maintenance reserve account (MRA) funds the inverter replacement in year 12.

## 4. Financial analysis

**Structure.** Debt is sculpted to a 1.30x DSCR on P50 cash flow available for debt service (CFADS), with gearing capped at 70%. The loan is in PHP at 9.5% over 15 years. Cost of equity is 14%. The full annual model is in [`data/cashflow_25yr_php.csv`](data/cashflow_25yr_php.csv).

![Cash flows](figures/02_cashflows.png)

![DSCR](figures/03_dscr.png)

### Scenario analysis

| # | Scenario | Project IRR | Equity IRR | Equity NPV (PHP M) | LCOE (PHP/kWh) | Min DSCR |
|---|---|---|---|---|---|---|
| 1 | Base (P50, bid 4.20) | 9.9% | 10.7% | −145 | 4.14 | 1.30 |
| 2 | P90 yield | 8.6% | 7.8% | −275 | 4.46 | 1.17 |
| 3 | Low tariff (3.60, near GEA-2 floor) | 7.3% | 5.4% | −402 | 4.14 | 1.04 |
| 4 | Interest rates +250 bp | 9.9% | 8.1% | −341 | 4.66 | 1.10 |
| 5 | Capex +15% | 7.9% | 6.8% | −431 | 4.65 | 1.28 |
| 6 | Curtailment 8% | 8.7% | 8.2% | −258 | 4.42 | 1.19 |
| 7 | Combined downside | 6.7% | 3.5% | −600 | 5.22 | 1.00 |
| 8 | Upside (bid at cap 4.48, capex −8%) | 12.6% | 18.0% | +129 | 3.88 | 1.43 |
| 9 | **Recommended: DFI debt 7.5%/18 yr, capex 0.53, bid 4.40** | **11.4%** | **18.2%** | **+141** | **3.77** | **1.72** |

Scenarios 2–8 hold the base-case debt schedule fixed to show stress on the lender. Scenario 9 re-sizes the debt. Source: [`data/scenarios.csv`](data/scenarios.csv).

### Sensitivity
Equity returns depend most on **capex, specific yield and tariff**. A ±20% change in any one of these moves equity IRR by about 15–22 points. Interest rate and O&M matter less, and curtailment at the 2% base level has little effect.

![Tornado](figures/04_tornado_equity_irr.png)

### Monte Carlo (5,000 runs)
The simulation draws seven inputs at once: yield (normal, σ = 4.5%), capex (triangular 0.50/0.55/0.68), curtailment, interest rate (8–12.5%), O&M, merchant price and FX (PHP 60/64/72). The distributions are deliberately **skewed to the downside** to reflect the current peso and rate environment.

| Metric | P10 | P50 | P90 |
|---|---|---|---|
| Equity IRR | 4.0% | 7.2% | 11.3% |
| Project IRR | 6.5% | 8.4% | 10.4% |
| Min DSCR | 1.06x | 1.20x | 1.33x |

Equity NPV is positive in only **2%** of runs, and minimum DSCR stays at or above 1.20x in **48%**. Without a better financing structure or a lower capex, the base case cannot be financed.

![Monte Carlo](figures/05_monte_carlo_equity_irr.png)

## 5. Economic and environmental analysis

- **Economic IRR: 18.0%, ENPV at a 10% social discount rate: PHP +1.10 B.** Taxes are treated as transfers and excluded. Carbon is valued at USD 40/t.
- **CO₂ avoided: 47,100 t/yr, 1.11 Mt over 25 years.** This uses the DOE Luzon–Visayas combined-margin emission factor for wind and solar, 0.6836 tCO₂/MWh (2015–2017 NGEF). The lifetime carbon value is about PHP 2.8 B undiscounted.
- **Jobs:** about 350 at the construction peak and about 20 permanent FTE.
- **Power prices:** the LCOE of USD 65/MWh lies within BNEF's USD 35–72/MWh range for new Philippine utility-scale solar. Daytime solar puts downward pressure on WESM prices.
- **Energy security:** the plant displaces imported coal and LNG generation.

Data: [`data/economic_environmental.csv`](data/economic_environmental.csv).

## 6. Risk assessment

![Risk matrix](figures/06_risk_matrix.png)

| ID | Risk | Rating | Key mitigation |
|---|---|---|---|
| R3 | Peso depreciation inflates USD capex | High | PHP-denominated EPC, or FX hedge at NTP |
| R4 | High interest rates (inflation 7%+) | High | DFI/green bond, fixed-rate tranche, swap |
| R1 | Transmission congestion and curtailment | High | Early NGCP system impact study; BESS-ready layout |
| R2 | GEA bid below break-even or not awarded | High | Bid at or above PHP 4.40; fallback RCOA/bilateral PPA |
| R6 | Typhoons and flooding | High | Wind-zone-rated structures, elevated equipment, CAT insurance |
| R5, R7 | EPC delay, land conversion and social licence | Medium | Fixed-price LSTK EPC; DAR conversion; agri-PV and benefit sharing |

Full register (10 risks, owners, scores): [`data/risk_register.csv`](data/risk_register.csv).

## 7. Recommendations

1. **Do not bid PHP 4.20 on commercial bank debt alone.** Under current macro conditions the break-even tariff is PHP 4.52/kWh.
2. **Arrange blended finance before the auction.** ADB, IFC, AIIB or a green bond at about 7.5% over 18 years is the single biggest lever after capex and tariff.
3. **Reduce FX exposure.** Lock the EPC price in PHP, or hedge at notice to proceed. Keep capex at or below USD 0.53/Wp.
4. **Make the yield bankable.** Install an on-site met station for 12 months and commission an independent P50/P90 yield report, since yield is the second-largest value driver.
5. **Secure the grid connection early.** Complete the NGCP System Impact Study before bidding, and keep a BESS-ready layout, since solar-plus-storage is the direction of future GEA rounds.
6. **Next step:** move to full feasibility, which covers the ESIA/ECC, the grid study, EPC tenders and lender term sheets.

## 8. Repository structure and reproduction

```
├── README.md                      ← this report
├── model/solar_model.py           ← full model (generates all data + figures)
├── data/
│   ├── assumptions.csv            ← every input, unit and source
│   ├── monthly_generation.csv     ← year-1 P50/P90 by month
│   ├── capex_breakdown.csv
│   ├── cashflow_25yr_php.csv      ← annual P&L, CFADS, DSCR, FCFF, FCFE
│   ├── results_summary.csv / key_indicators.csv
│   ├── scenarios.csv
│   ├── sensitivity_tornado.csv
│   ├── monte_carlo_runs.csv / monte_carlo_summary.csv
│   ├── economic_environmental.csv
│   └── risk_register.csv
├── figures/                       ← 7 PNG charts
└── requirements.txt
```

```bash
pip install -r requirements.txt
python model/solar_model.py   # regenerates /data and /figures
```

To test your own case, edit the values in the `A` dictionary in `model/solar_model.py` (also exported to `assumptions.csv`) and re-run.

## 9. Limitations
- This is a pre-feasibility model. The yield is benchmark-based, not a site-specific PVsyst simulation.
- The GEA tariff is modelled as flat in nominal terms. Actual Green Energy Tariff indexation terms should be checked in the final REPA.
- The emission factor is the 2015–2017 DOE NGEF. A newer 2019–2021 factor appears in PEP 2023–2050 Vol. III and should replace it at the feasibility stage.
- Corporate tax is simplified: no NOLCO, and depreciation is straight-line. Debt is sized on P50; lenders may size on P90.

## References
- DOE, Philippine Energy Plan 2023–2050; National Grid Emission Factor 2015–2017: https://legacy.doe.gov.ph/node/11258
- ERC Resolution No. 9 s.2025 (GEA-4 reserve prices), via DOE: https://legacy.doe.gov.ph/press-releases/doe-x-doh-moa-signing?page=14 and Inquirer: https://plus.inquirer.net/?p=290152
- Argus Media, GEA-4 final awards: https://www.argusmedia.com/en/news-and-insights/latest-market-news/2751916-philippines-awards-solar-storage-wind-power-approvals
- Malaya, GEA-2 results: https://malaya.com.ph/business-news/cheapest-power-sourced-from-gea2-at-p3-5950-kwh
- Aurora Energy Research, GEA-4 capture prices: https://powerphilippines.com/?p=22798
- DOE, RE developers incentives (RA 9513): https://doe.gov.ph/node/3258
- DOE eFOI, utility-scale solar cost ranges: https://foi.gov.ph/agencies/doe/energy-data-doe-832369009828
- BNEF, Philippines solar LCOE: https://about.bnef.com/?p=12881
- Chambers, Renewable Energy 2026, Philippines: https://chambers.com/practice-guides/guides/renewable-energy-2026/philippines/law-and-practice
- Pintor et al., AHP for ground-mounted PV in Central Luzon (GHI): https://core.ac.uk/download/220128659.pdf
- GMA News, peso and inflation, Dec 2026: https://www.gmanetwork.com/news/money/economy/1011683/peso-inches-up-to-p64-055-1/story/

## License
MIT. Free to reuse with attribution.
