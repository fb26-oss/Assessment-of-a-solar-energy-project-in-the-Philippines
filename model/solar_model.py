"""
Project assessment model — 50 MWp ground-mounted solar PV, Nueva Ecija (Central Luzon), Philippines.

Reproducible: `python model/solar_model.py` regenerates every CSV in /data and every PNG in /figures.
All inputs live in data/assumptions.csv (edit there, re-run).

Author: Frédéric Oben Bomba (financial economist) — illustrative pre-feasibility model.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA, FIG = ROOT / "data", ROOT / "figures"
DATA.mkdir(exist_ok=True); FIG.mkdir(exist_ok=True)

# ---------------------------------------------------------------- palette (validated reference instance)
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({
    "font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": INK2, "xtick.color": INK2,
    "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "axes.spines.top": False, "axes.spines.right": False, "axes.titlecolor": INK,
    "axes.titleweight": "bold", "axes.titlesize": 11, "figure.dpi": 150,
})

# ---------------------------------------------------------------- 1. assumptions
A = {  # key: (value, unit, category, source / rationale)
    "capacity_dc_mwp":      (50.0,  "MWp",        "Technical", "Design choice; typical GEA ground-mount block"),
    "dc_ac_ratio":          (1.25,  "x",          "Technical", "Industry practice"),
    "specific_yield_p50":   (1420., "kWh/kWp/yr", "Technical", "Central Luzon GHI ~4.73 kWh/m2/day (UP Diliman AHP study) x tilt gain x PR 0.80"),
    "p90_haircut":          (0.07,  "share",      "Technical", "Typical inter-annual + model uncertainty"),
    "degradation":          (0.005, "/yr",        "Technical", "Tier-1 mono PERC/TOPCon warranty"),
    "availability":         (0.99,  "share",      "Technical", "O&M contract guarantee"),
    "curtailment":          (0.02,  "share",      "Technical", "Luzon transmission congestion allowance"),
    "project_life":         (25,    "yr",         "Technical", "Module warranty horizon"),
    "construction_months":  (14,    "months",     "Technical", "Benchmark for 50 MWp in Luzon"),
    "fx_php_usd":           (64.0,  "PHP/USD",    "Macro",     "Spot ~PHP 64/USD, Dec 2026"),
    "capex_usd_per_wp":     (0.55,  "USD/Wp",     "Cost",      "PHP ~35M/MWp: within DOE range PHP 40-100M/MW lower bound area; above ACWA New Clark City floor USD 0.40M/MW"),
    "opex_usd_per_kwp_yr":  (9.0,   "USD/kWp/yr", "Cost",      "O&M, security, monitoring"),
    "insurance_pct_capex":  (0.004, "/yr",        "Cost",      "Property & BI cover"),
    "land_lease_php_ha":    (60000, "PHP/ha/yr",  "Cost",      "Agricultural land, Nueva Ecija"),
    "land_ha":              (60,    "ha",         "Cost",      "~1.2 ha/MWp"),
    "realty_tax_rate":      (0.015, "/yr",        "Tax",       "RA 9513 special realty tax cap on equipment"),
    "inverter_replace_yr":  (12,    "yr",         "Cost",      "Central/string inverter mid-life"),
    "inverter_replace_usd_per_wp": (0.03, "USD/Wp", "Cost",   "Replacement cost"),
    "opex_escalation":      (0.04,  "/yr",        "Macro",     "Long-run PH CPI assumption"),
    "tariff_gea":           (4.20,  "PHP/kWh",    "Revenue",   "Assumed bid below GEA-4 ground-mount cap PHP 4.4832/kWh"),
    "tariff_escalation":    (0.0,   "/yr",        "Revenue",   "Conservative: flat nominal GET"),
    "contract_years":       (20,    "yr",         "Revenue",   "GEA REPA term"),
    "merchant_price":       (3.80,  "PHP/kWh",    "Revenue",   "Post-contract WESM solar capture price, Luzon (low end of Aurora range)"),
    "ith_years":            (7,     "yr",         "Tax",       "RA 9513 income tax holiday"),
    "cit_after_ith":        (0.10,  "share",      "Tax",       "RA 9513 preferential CIT"),
    "debt_share":           (0.70,  "share",      "Finance",   "Maximum gearing (cap on sculpted debt)"),
    "target_dscr":          (1.30,  "x",          "Finance",   "Sculpting DSCR on P50 CFADS"),
    "interest_rate":        (0.095, "/yr",        "Finance",   "PHP term loan; BSP policy rate ~5% + spread"),
    "debt_tenor":           (15,    "yr",         "Finance",   "Local bank / DFI blend"),
    "cost_of_equity":       (0.14,  "/yr",        "Finance",   "PH country risk + project premium"),
    "grid_ef":              (0.6836,"tCO2/MWh",   "Economic",  "DOE NGEF 2015-2017, Luzon-Visayas CM (wind & solar)"),
    "carbon_value_usd":     (40.0,  "USD/tCO2",   "Economic",  "Shadow carbon price, base case"),
    "social_discount":      (0.10,  "/yr",        "Economic",  "NEDA-style social discount rate"),
    "jobs_construction":    (350,   "peak jobs",  "Economic",  "~7 jobs/MWp at peak"),
    "jobs_operations":      (20,    "FTE",        "Economic",  "O&M + security"),
}
pd.DataFrame([{"parameter": k, "value": v[0], "unit": v[1], "category": v[2], "source_or_rationale": v[3]}
              for k, v in A.items()]).to_csv(DATA / "assumptions.csv", index=False)
P = {k: v[0] for k, v in A.items()}

# ---------------------------------------------------------------- 2. monthly generation profile
months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
ghi = np.array([4.30, 5.05, 5.80, 6.15, 6.02, 5.05, 4.45, 4.20, 4.35, 4.25, 4.05, 3.71])  # kWh/m2/day, Central Luzon shape
days = np.array([31,28,31,30,31,30,31,31,30,31,30,31])
share = ghi * days / (ghi * days).sum()
yr1 = P["capacity_dc_mwp"] * P["specific_yield_p50"] * P["availability"] * (1 - P["curtailment"])  # MWh
monthly = pd.DataFrame({"month": months, "ghi_kwh_m2_day": ghi,
                        "energy_mwh_p50": (share * yr1).round(0)})
monthly["energy_mwh_p90"] = (monthly.energy_mwh_p50 * (1 - P["p90_haircut"])).round(0)
monthly.to_csv(DATA / "monthly_generation.csv", index=False)

# ---------------------------------------------------------------- 3. financial model
def run(p, export=False, debt_sched=None):
    life = int(p["project_life"]); yrs = np.arange(1, life + 1)
    mwp = p["capacity_dc_mwp"]
    capex = p["capex_usd_per_wp"] * mwp * 1e6 * p["fx_php_usd"]
    energy = mwp * p["specific_yield_p50"] * p["availability"] * (1 - p["curtailment"]) * (1 - p["degradation"]) ** (yrs - 1)
    price = np.where(yrs <= p["contract_years"],
                     p["tariff_gea"] * (1 + p["tariff_escalation"]) ** (yrs - 1),
                     p["merchant_price"])
    revenue = energy * 1000 * price
    esc = (1 + p["opex_escalation"]) ** (yrs - 1)
    om = p["opex_usd_per_kwp_yr"] * mwp * 1000 * p["fx_php_usd"] * esc
    ins = p["insurance_pct_capex"] * capex * esc
    land = p["land_lease_php_ha"] * p["land_ha"] * esc
    dep = np.full(life, capex / life)
    nbv = capex - dep.cumsum() + dep
    realty = p["realty_tax_rate"] * 0.8 * nbv          # equipment ~80% of capex
    ry = int(p["inverter_replace_yr"])
    inv_cost = p["inverter_replace_usd_per_wp"] * mwp * 1e6 * p["fx_php_usd"] * (1 + p["opex_escalation"]) ** (ry - 1)
    inv = np.where(yrs <= ry, inv_cost / ry, 0.0)   # maintenance reserve account contributions
    opex = om + ins + land + realty
    ebitda = revenue - opex
    # debt: sculpted to target DSCR on CFADS (tax approximated pre-interest for sizing), capped by gearing
    r = p["interest_rate"]; n = int(p["debt_tenor"])
    tax_rate = np.where(yrs <= p["ith_years"], 0.0, p["cit_after_ith"])
    cfads_pre = ebitda - np.maximum(ebitda - dep, 0) * tax_rate - inv
    if debt_sched is None:
        ds_target = cfads_pre[:n] / p["target_dscr"]
        debt = min(np.sum(ds_target / (1 + r) ** np.arange(1, n + 1)), p["debt_share"] * capex)
        scale = debt / np.sum(ds_target / (1 + r) ** np.arange(1, n + 1))
        ds_t = ds_target * scale
        bal = debt; prin_sched = np.zeros(n)
        for i in range(n):
            prin_sched[i] = ds_t[i] - bal * r; bal -= prin_sched[i]
        debt_sched = prin_sched
    debt = debt_sched.sum()
    interest = np.zeros(life); principal = np.zeros(life); bal = debt
    for i in range(n):
        interest[i] = bal * r; principal[i] = debt_sched[i]; bal -= principal[i]
    ebt = ebitda - dep - interest
    tax = np.maximum(ebt, 0) * tax_rate
    cfads = ebitda - tax - inv
    fcff = ebitda - np.maximum(ebitda - dep, 0) * tax_rate - inv     # unlevered
    fcfe = cfads - interest - principal
    ds = interest + principal
    dscr = np.where(ds > 0, cfads / np.where(ds > 0, ds, 1), np.nan)
    eq = capex - debt
    wacc = p["debt_share"] * r * (1 - p["cit_after_ith"]) + (1 - p["debt_share"]) * p["cost_of_equity"]
    disc = lambda rate, cf: np.sum(cf / (1 + rate) ** yrs)
    npv_proj = disc(wacc, fcff) - capex
    npv_eq = disc(p["cost_of_equity"], fcfe) - eq
    irr_p = irr(np.r_[-capex, fcff]); irr_e = irr(np.r_[-eq, fcfe])
    # LCOE (real-ish, discounted at WACC)
    lcoe = (capex + disc(wacc, opex + inv)) / disc(wacc, energy * 1000)
    cum = np.cumsum(fcfe) - eq
    payback = next((int(y) for y, c in zip(yrs, cum) if c >= 0), None)
    out = dict(capex_php=capex, capex_usd=capex / p["fx_php_usd"], wacc=wacc, npv_project_php=npv_proj,
               npv_equity_php=npv_eq, project_irr=irr_p, equity_irr=irr_e, lcoe_php_kwh=lcoe,
               lcoe_usd_mwh=lcoe * 1000 / p["fx_php_usd"], min_dscr=np.nanmin(dscr[:n]),
               avg_dscr=np.nanmean(dscr[:n]), equity_payback_yr=payback, yr1_energy_mwh=energy[0],
               debt_php=debt, gearing=debt / capex)
    out["_sched"] = debt_sched
    if export:
        cf = pd.DataFrame({"year": yrs, "energy_mwh": energy, "price_php_kwh": price, "revenue": revenue,
                           "om": om, "insurance": ins, "land_lease": land, "realty_tax": realty, "opex_total": opex,
                           "ebitda": ebitda, "depreciation": dep, "interest": interest, "principal": principal,
                           "tax": tax, "mra_contribution": inv, "cfads": cfads, "dscr": dscr,
                           "fcff_project": fcff, "fcfe_equity": fcfe, "cumulative_equity_cf": cum})
        return out, cf
    return out

def irr(cf, lo=-0.99, hi=1.0):
    f = lambda r: np.sum(cf / (1 + r) ** np.arange(len(cf)))
    if f(lo) * f(hi) > 0: return np.nan
    for _ in range(200):
        m = (lo + hi) / 2
        if f(lo) * f(m) <= 0: hi = m
        else: lo = m
    return (lo + hi) / 2

base, cf = run(P, export=True)
SCHED = base.pop("_sched")
num = cf.columns.drop(["year", "price_php_kwh", "dscr"])
cf[num] = cf[num].round(0); cf["dscr"] = cf["dscr"].round(2)
cf.to_csv(DATA / "cashflow_25yr_php.csv", index=False)
pd.DataFrame([{"metric": k, "value": round(float(v), 4) if v is not None else None} for k, v in base.items()]) \
    .to_csv(DATA / "results_summary.csv", index=False)

# ---------------------------------------------------------------- 4. scenarios
scen_defs = {
    "Base (P50)": {},
    "P90 yield": {"specific_yield_p50": P["specific_yield_p50"] * (1 - P["p90_haircut"])},
    "Low tariff (GEA-2 floor 3.60)": {"tariff_gea": 3.60},
    "High rates (+250 bp)": {"interest_rate": P["interest_rate"] + 0.025, "cost_of_equity": P["cost_of_equity"] + 0.025},
    "Capex +15%": {"capex_usd_per_wp": P["capex_usd_per_wp"] * 1.15},
    "Heavy curtailment (8%)": {"curtailment": 0.08},
    "Downside combined": {"specific_yield_p50": P["specific_yield_p50"] * 0.93, "capex_usd_per_wp": P["capex_usd_per_wp"] * 1.10,
                          "curtailment": 0.05, "interest_rate": P["interest_rate"] + 0.015},
    "Upside (cap tariff 4.48)": {"tariff_gea": 4.4832, "capex_usd_per_wp": P["capex_usd_per_wp"] * 0.92},
    "Recommended: blended DFI finance + bid 4.40": {"tariff_gea": 4.40, "interest_rate": 0.075, "debt_tenor": 18,
                                                    "capex_usd_per_wp": 0.53, "_resize": True},
}
rows = []
for name, d in scen_defs.items():
    resize = d.pop("_resize", False)
    r = run({**P, **d}, debt_sched=None if resize else SCHED); rows.append({"scenario": name, **{k: r[k] for k in
            ["project_irr", "equity_irr", "npv_project_php", "npv_equity_php", "lcoe_php_kwh", "min_dscr", "equity_payback_yr", "gearing"]}})
scen = pd.DataFrame(rows)
scen.round(4).to_csv(DATA / "scenarios.csv", index=False)

# ---------------------------------------------------------------- 5. tornado sensitivity (±20%)
tor_vars = {"tariff_gea": "GEA tariff", "specific_yield_p50": "Specific yield", "capex_usd_per_wp": "Capex",
            "interest_rate": "Interest rate", "opex_usd_per_kwp_yr": "O&M cost", "curtailment": "Curtailment",
            "merchant_price": "Merchant price (yr 21-25)"}
trows = []
for k, lab in tor_vars.items():
    lo = run({**P, k: P[k] * 0.8}, debt_sched=SCHED if k != "debt_share" else None)["equity_irr"]; hi = run({**P, k: P[k] * 1.2}, debt_sched=SCHED if k != "debt_share" else None)["equity_irr"]
    trows.append({"variable": lab, "low_minus20pct": lo, "high_plus20pct": hi, "swing": abs(hi - lo)})
tor = pd.DataFrame(trows).sort_values("swing")
tor.round(4).to_csv(DATA / "sensitivity_tornado.csv", index=False)

# break-even tariff (equity NPV = 0)
lo_t, hi_t = 2.0, 6.0
for _ in range(60):
    m = (lo_t + hi_t) / 2
    if run({**P, "tariff_gea": m})["npv_equity_php"] > 0: hi_t = m
    else: lo_t = m
breakeven_tariff = (lo_t + hi_t) / 2

# ---------------------------------------------------------------- 6. Monte Carlo
rng = np.random.default_rng(42); N = 5000
mc = []
for _ in range(N):
    d = {"specific_yield_p50": rng.normal(P["specific_yield_p50"], P["specific_yield_p50"] * 0.045),
         "capex_usd_per_wp": rng.triangular(0.50, 0.55, 0.68),
         "curtailment": rng.triangular(0.0, 0.02, 0.08),
         "interest_rate": rng.triangular(0.08, 0.095, 0.125),
         "opex_usd_per_kwp_yr": rng.triangular(7.5, 9.0, 12.0),
         "merchant_price": rng.uniform(2.8, 4.8),
         "fx_php_usd": rng.triangular(60, 64, 72)}
    # FX: capex is USD-denominated equipment, tariff in PHP -> weaker peso raises PHP capex
    r = run({**P, **d}, debt_sched=SCHED); mc.append({**d, "equity_irr": r["equity_irr"], "project_irr": r["project_irr"],
                                    "npv_equity_php": r["npv_equity_php"], "min_dscr": r["min_dscr"]})
mc = pd.DataFrame(mc)
mc.round(5).to_csv(DATA / "monte_carlo_runs.csv", index=False)
mc_sum = pd.DataFrame({
    "metric": ["equity_irr", "project_irr", "npv_equity_php", "min_dscr"],
    "p10": [mc[c].quantile(.10) for c in ["equity_irr", "project_irr", "npv_equity_php", "min_dscr"]],
    "p50": [mc[c].quantile(.50) for c in ["equity_irr", "project_irr", "npv_equity_php", "min_dscr"]],
    "p90": [mc[c].quantile(.90) for c in ["equity_irr", "project_irr", "npv_equity_php", "min_dscr"]],
})
prob_npv_pos = (mc.npv_equity_php > 0).mean()
prob_dscr_ok = (mc.min_dscr >= 1.20).mean()
mc_sum.round(4).to_csv(DATA / "monte_carlo_summary.csv", index=False)

# ---------------------------------------------------------------- 7. economic & environmental
energy = cf.energy_mwh.values; yrs = cf.year.values
co2 = energy * P["grid_ef"]
carbon_php = co2 * P["carbon_value_usd"] * P["fx_php_usd"]
econ = pd.DataFrame({"year": yrs, "energy_mwh": energy.round(0), "co2_avoided_t": co2.round(0),
                     "carbon_value_php": carbon_php.round(0)})
econ.to_csv(DATA / "economic_environmental.csv", index=False)
# ENPV: economic flows = financial FCFF before taxes (transfers) + carbon benefit, social discount rate
econ_flows = cf.ebitda.values - cf.mra_contribution.values + carbon_php
enpv = np.sum(econ_flows / (1 + P["social_discount"]) ** yrs) - base["capex_php"]
eirr = irr(np.r_[-base["capex_php"], econ_flows])
households = energy[0] * 1000 / (200 * 12)   # ~200 kWh/month household

# ---------------------------------------------------------------- 8. risk register
risks = [
    ("R1", "Grid / transmission", "Curtailment from NGCP congestion in Central Luzon", 3, 4, "Early SIS/FS with NGCP; 2% base curtailment; BESS-ready layout", "Developer"),
    ("R2", "Revenue", "GEA bid too low / not awarded", 3, 4, "Bid >= break-even tariff + margin; fallback bilateral PPA with DU or RCOA buyer", "Developer"),
    ("R3", "Macro / FX", "Peso depreciation raises USD-denominated capex", 4, 3, "Lock EPC in PHP or hedge at NTP; PHP debt", "Sponsor / lender"),
    ("R4", "Finance", "Higher interest rates (inflation 7%+)", 4, 3, "Fixed-rate tranche, DFI/green bond, interest-rate swap", "Lender"),
    ("R5", "Construction", "EPC delay, typhoon season, cost overrun", 3, 3, "Fixed-price LSTK EPC, LDs, 5% contingency, dry-season civil works", "EPC"),
    ("R6", "Climate / physical", "Typhoon wind loads and flooding", 3, 4, "Structures rated per NSCP wind zone; elevated inverters; CAT insurance", "Owner / insurer"),
    ("R7", "Land / social", "Agricultural land conversion, tenant farmers, IP claims", 3, 3, "DAR conversion, FPIC where needed, agri-PV option, benefit-sharing", "Developer"),
    ("R8", "Regulatory", "Permit delays (ECC, LGU, ERC) despite EVOSS", 3, 2, "Permit tracker; EVOSS filing; LGU engagement", "Developer"),
    ("R9", "Technical", "Yield below P50 (soiling, heat, degradation)", 2, 3, "On-site met station 12 months; bankable P50/P90 report; cleaning schedule", "Owner"),
    ("R10", "Supply chain", "Module trade restrictions / forced-labour screening", 2, 2, "Diversified Tier-1 suppliers; traceability clauses", "Procurement"),
]
rr = pd.DataFrame(risks, columns=["id", "category", "risk", "likelihood_1_5", "impact_1_5", "mitigation", "owner"])
rr["score"] = rr.likelihood_1_5 * rr.impact_1_5
rr["rating"] = pd.cut(rr.score, [0, 6, 11, 25], labels=["Low", "Medium", "High"])
rr.to_csv(DATA / "risk_register.csv", index=False)

# ---------------------------------------------------------------- 9. capex breakdown
capex_items = {"PV modules": 0.30, "Inverters & transformers": 0.12, "Mounting structures": 0.13,
               "Electrical BOS & cabling": 0.12, "Civil works & land prep": 0.08, "Grid interconnection (69 kV)": 0.10,
               "Development, permits, owner's costs": 0.10, "Contingency": 0.05}
cb = pd.DataFrame({"item": list(capex_items), "share": list(capex_items.values())})
cb["php_m"] = (cb.share * base["capex_php"] / 1e6).round(1); cb["usd_m"] = (cb.share * base["capex_usd"] / 1e6).round(2)
cb.to_csv(DATA / "capex_breakdown.csv", index=False)

# ---------------------------------------------------------------- 10. figures
def save(fig, name):
    fig.tight_layout(); fig.savefig(FIG / name, bbox_inches="tight", facecolor="white"); plt.close(fig)

# monthly generation
fig, ax = plt.subplots(figsize=(8, 3.6))
ax.bar(months, monthly.energy_mwh_p50 / 1000, color=BLUE, width=0.6, label="P50")
ax.plot(months, monthly.energy_mwh_p90 / 1000, color=ORANGE, lw=2, marker="o", ms=5, label="P90")
ax.set_ylabel("GWh"); ax.set_title("Monthly energy, year 1 (P50 vs P90)"); ax.legend(frameon=False)
ax.grid(axis="x", visible=False); save(fig, "01_monthly_generation.png")

# revenue vs opex vs debt service
fig, ax = plt.subplots(figsize=(8, 3.8))
ax.plot(cf.year, cf.revenue / 1e6, color=BLUE, lw=2, label="Revenue")
ax.plot(cf.year, cf.cfads / 1e6, color=AQUA, lw=2, label="CFADS")
ax.plot(cf.year, (cf.interest + cf.principal) / 1e6, color=ORANGE, lw=2, label="Debt service")
ax.axvline(P["contract_years"] + 0.5, color=INK2, lw=1, ls="--")
ax.text(P["contract_years"] + 0.7, ax.get_ylim()[1] * 0.95, "GEA contract ends", color=INK2, fontsize=8, va="top")
ax.set_xlabel("Operating year"); ax.set_ylabel("PHP million"); ax.set_title("Cash flow available for debt service vs debt service")
ax.legend(frameon=False, ncol=3, loc="lower left"); save(fig, "02_cashflows.png")

# DSCR
fig, ax = plt.subplots(figsize=(8, 3.2))
n = int(P["debt_tenor"])
ax.bar(cf.year[:n], cf.dscr[:n], color=BLUE, width=0.6)
ax.axhline(1.20, color=ORANGE, lw=2); ax.text(n + 0.3, 1.20, "Covenant 1.20x", color=INK2, fontsize=8, va="center")
ax.set_xlabel("Operating year"); ax.set_ylabel("DSCR (x)"); ax.set_title("Debt service coverage ratio")
ax.grid(axis="x", visible=False); save(fig, "03_dscr.png")

# tornado
fig, ax = plt.subplots(figsize=(8, 4))
b = base["equity_irr"] * 100; y = np.arange(len(tor))
for i, (_, r) in enumerate(tor.iterrows()):
    ax.barh(i, r.low_minus20pct * 100 - b, left=b, color=ORANGE, height=0.6)
    ax.barh(i, r.high_plus20pct * 100 - b, left=b, color=BLUE, height=0.6)
ax.axvline(b, color=INK, lw=1); ax.set_yticks(y); ax.set_yticklabels(tor.variable)
ax.set_xlabel("Equity IRR (%)"); ax.set_title(f"Equity IRR sensitivity, each input ±20% (base {b:.1f}%)")
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=ORANGE, label="Input −20%"), Patch(color=BLUE, label="Input +20%")], frameon=False, loc="lower right")
ax.grid(axis="y", visible=False); save(fig, "04_tornado_equity_irr.png")

# Monte Carlo histogram
fig, ax = plt.subplots(figsize=(8, 3.6))
ax.hist(mc.equity_irr.dropna() * 100, bins=50, color=BLUE, edgecolor="white", linewidth=0.5)
ax.axvline(P["cost_of_equity"] * 100, color=ORANGE, lw=2)
ax.text(P["cost_of_equity"] * 100 + 0.2, ax.get_ylim()[1] * 0.9, f"Cost of equity {P['cost_of_equity']*100:.0f}%", color=INK2, fontsize=8)
ax.set_xlabel("Equity IRR (%)"); ax.set_ylabel("Runs"); ax.set_title(f"Monte Carlo, {N:,} runs: P(equity NPV > 0) = {prob_npv_pos:.0%}")
ax.grid(axis="x", visible=False); save(fig, "05_monte_carlo_equity_irr.png")

# risk heatmap
fig, ax = plt.subplots(figsize=(6, 5))
for L in range(1, 6):
    for I in range(1, 6):
        s = L * I; c = "#e8f3ec" if s <= 6 else ("#fdf1dc" if s <= 11 else "#fbe3e3")
        ax.add_patch(plt.Rectangle((I - 0.5, L - 0.5), 1, 1, color=c, ec="white", lw=2))
from collections import defaultdict
cells = defaultdict(list)
for _, r in rr.iterrows(): cells[(r.impact_1_5, r.likelihood_1_5)].append(r.id)
for (I, L), ids in cells.items():
    ax.text(I, L, "\n".join(ids), ha="center", va="center", fontsize=8, color=INK)
ax.set_xlim(0.5, 5.5); ax.set_ylim(0.5, 5.5); ax.set_xticks(range(1, 6)); ax.set_yticks(range(1, 6))
ax.set_xlabel("Impact"); ax.set_ylabel("Likelihood"); ax.set_title("Risk matrix (see risk_register.csv)"); ax.grid(False)
save(fig, "06_risk_matrix.png")

# capex breakdown
fig, ax = plt.subplots(figsize=(8, 3.6))
cbs = cb.sort_values("usd_m")
ax.barh(cbs.item, cbs.usd_m, color=BLUE, height=0.6)
for i, v in enumerate(cbs.usd_m): ax.text(v + 0.1, i, f"{v:.1f}", va="center", fontsize=8, color=INK2)
ax.set_xlabel("USD million"); ax.set_title(f"Capex breakdown (total USD {base['capex_usd']/1e6:.1f}M)")
ax.grid(axis="y", visible=False); save(fig, "07_capex_breakdown.png")

# ---------------------------------------------------------------- 11. key numbers for report
key = {**base, "breakeven_tariff": breakeven_tariff, "prob_npv_pos": prob_npv_pos, "prob_dscr_ok": prob_dscr_ok,
       "co2_yr1": co2[0], "co2_life": co2.sum(), "enpv_php": enpv, "eirr": eirr, "households": households}
pd.Series(key).to_csv(DATA / "key_indicators.csv", header=["value"])
print(pd.Series(key).to_string()); print(scen.round(3).to_string()); print(mc_sum.round(3).to_string()); print(tor.round(3).to_string())
