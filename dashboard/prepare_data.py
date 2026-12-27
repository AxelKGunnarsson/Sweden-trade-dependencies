"""Collect what the dashboard needs from data/results and data/trade_clean.duckdb, and save small CSV files in
data/dashboard/. Nothing is calculated again: every number comes from the notebooks' saved results.

Run from the project folder:  python dashboard/prepare_data.py
"""
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "data" / "results"
OUT = ROOT / "data" / "dashboard"
BATTERY = "85076000"
YEARS = [2021, 2022, 2023, 2024, 2025]

EU_NAMES = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "HR": "Croatia", "CY": "Cyprus", "CZ": "Czechia",
            "DK": "Denmark", "EE": "Estonia", "FI": "Finland", "FR": "France", "DE": "Germany", "GR": "Greece",
            "HU": "Hungary", "IE": "Ireland", "IT": "Italy", "LV": "Latvia", "LT": "Lithuania", "LU": "Luxembourg",
            "MT": "Malta", "NL": "Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SK": "Slovakia",
            "SI": "Slovenia", "ES": "Spain", "SE": "Sweden"}
COUNTRY_SHORT = {"United States": "US", "China": "China", "Russia": "Russia"}
SHORT_INPUT = {"Metal magnets": "magnets", "Lithium-ion batteries": "batteries", "Printed circuits": "circuit boards",
               "Forged bars, other steel": "forged steel bars", "Magnesium, alloyed": "magnesium, alloyed",
               "Magnesium, pure": "magnesium, pure", "Manganese metal": "manganese", "Cortisone and similar": "cortisone"}
SHORT_PRODUCT = {"Alloyed aluminium sheets": "Aluminium", "Gears and gearboxes": "Gears", "Cortisone medicines": "Medicines",
                 "Vehicle traction motors": "Vehicle motors"}   # so every link fits on one line
DRONE_NAMES = {"88062210": "Drones, 250 g to 7 kg", "88062110": "Drones, up to 250 g"}   # max take-off weight, from the CN names


def read(name):
    return pd.read_csv(RESULTS / name, dtype={"cn8": str}, encoding="utf-8-sig")


def check(label, found, expected):
    if found != expected:
        raise SystemExit(f"Check failed: {label} is {found}, expected {expected}. Re-run the notebooks before the dashboard.")


with duckdb.connect(str(ROOT / "data" / "trade_clean.duckdb"), read_only=True) as con:
    dependent = con.execute("SELECT COUNT(*) FROM dependent").fetchall()[0][0]
    particularly = con.execute("SELECT COUNT(*) FROM vulnerability "
                               "WHERE particularly_vulnerable AND status = '1 Established'").fetchall()[0][0]
    risk = con.execute("SELECT iso2, country FROM risk_countries").df()
    # All particularly vulnerable products that are established, new or rising (not fading). The 2021 share is only for
    # comparison, with the same formula as the 2025 share in notebook 01's top 20: risk countries' share of non-EU
    # imports times the non-EU share of supply. It does not change the list or the status.
    direct_all = con.execute("""
        WITH r AS (SELECT cn8, year, SUM(value_tkr) FILTER (WHERE partner IN (SELECT iso2 FROM risk_countries))
                                     / SUM(value_tkr) AS risk_share
                   FROM imports_by_country WHERE year IN (2021, 2025) GROUP BY cn8, year),
             m AS (SELECT cn8, ARG_MAX(partner, value_tkr) AS risk_country, SUM(value_tkr) / 1000 AS msek_from_risk
                   FROM imports_by_country WHERE year = 2025 AND partner IN (SELECT iso2 FROM risk_countries) GROUP BY cn8)
        SELECT v.cn8, v.status, c.country, m.msek_from_risk,
               100 * r21.risk_share * s21.supply_share AS pct_2021, 100 * r25.risk_share * s25.supply_share AS pct_2025
        FROM vulnerability v
        JOIN m USING (cn8)
        LEFT JOIN risk_countries c ON c.iso2 = m.risk_country
        LEFT JOIN r r21 ON r21.cn8 = v.cn8 AND r21.year = 2021
        LEFT JOIN supply_shares s21 ON s21.cn8 = v.cn8 AND s21.year = 2021
        LEFT JOIN r r25 ON r25.cn8 = v.cn8 AND r25.year = 2025
        LEFT JOIN supply_shares s25 ON s25.cn8 = v.cn8 AND s25.year = 2025
        WHERE v.particularly_vulnerable AND v.status <> '4 Fading'
        ORDER BY m.msek_from_risk DESC
    """).df()

names = pd.read_csv(ROOT / "dashboard" / "product_names.csv", dtype={"cn8": str}).set_index("cn8")
by_year = read("indirect_by_year.csv").set_index("cn8")
all_products = read("indirect_all_products_2025.csv").set_index("cn8")

# Direct (notebook 01): the top 20 particularly vulnerable products, largest imports from risk countries first
top20 = read("top20_vulnerable_2025.csv")
direct = pd.DataFrame({"cn8": top20["cn8"], "product": top20["cn8"].map(names["english_name"]),
                       "short": top20["cn8"].map(names["short_name"]) + " (" + top20["country"].map(COUNTRY_SHORT).fillna(top20["country"]) + ")",
                       "status": top20["status"].str[2:], "country": top20["country"],
                       "msek_from_risk": top20["msek_from_risk"], "pct_of_supply": top20["pct_of_supply"]})
if direct["product"].isna().any() or direct["short"].isna().any():
    raise SystemExit("A name is missing in dashboard/product_names.csv")

direct_all["status"] = direct_all["status"].str[2:]
direct_all.insert(1, "product", direct_all["cn8"].map(names["english_name"]))
if direct_all["product"].isna().any():
    raise SystemExit("An English name is missing in dashboard/product_names.csv: " + ", ".join(direct_all.loc[direct_all["product"].isna(), "cn8"]))

# Through other EU countries (notebook 02): the 20 highlighted products and all 43 tested
final20 = read("final_hidden_dependencies.csv")
final20["name"] = final20["cn8"].map(DRONE_NAMES).fillna(final20["name"])
indirect = pd.DataFrame({"cn8": final20["cn8"], "product": final20["name"], "area": final20["area"],
                         "direct_pct": final20["direct"], "total_pct": final20["total"],
                         "route": final20["route"].map(EU_NAMES),
                         "total_2021": final20["cn8"].map(by_year["total_pct_2021"])})
tested = read("established_hidden_strict_test.csv")
tested["name"] = tested["cn8"].map(DRONE_NAMES).fillna(tested["name"])
tested["route"] = tested["cn8"].map(all_products["main_route"]).map(EU_NAMES)
for year in YEARS:
    tested[f"total_{year}"] = tested["cn8"].map(by_year[f"total_pct_{year}"])

# All 47 products that pass the three reliability checks: 43 established, 3 new, 1 with too little history
history = pd.read_csv(RESULTS / "hidden_dependencies_2021_2025.csv", dtype=str, encoding="utf-8-sig").rename(columns={"Unnamed: 0": "cn8"})
strongest = history[history["strongest"] == "yes"].set_index("cn8")
hidden_2025 = read("hidden_dependencies_2025.csv").set_index("cn8")
tested_by_code = tested.set_index("cn8")
eu_table = pd.DataFrame({"cn8": strongest.index,
                         "product": [tested_by_code["name"].get(c, names["english_name"].get(c)) for c in strongest.index],
                         "status": strongest["group"].values})
# Only China's share is saved for notebook 02: China if it is more than half of the total share from risk countries
china_part = (hidden_2025["china_total"] / hidden_2025["total"]).reindex(eu_table["cn8"]).values
eu_table["risk_country"] = ["China" if x > 0.5 else "Other risk countries" for x in china_part]
eu_table["route"] = eu_table["cn8"].map(all_products["main_route"]).map(EU_NAMES)
eu_table["direct_2025"] = eu_table["cn8"].map(all_products["direct_pct"])
eu_table["total_2021"] = eu_table["cn8"].map(by_year["total_pct_2021"])
eu_table["total_2025"] = eu_table["cn8"].map(by_year["total_pct_2025"])
eu_table["strict_test"] = [("Passes" if tested_by_code.loc[c, "passes_strict_test"] else "Fails") if c in tested_by_code.index
                           else "Not tested" for c in eu_table["cn8"]]
eu_table["reason"] = [tested_by_code["reason_left_out"].fillna("").get(c, "Not established, so not considered") for c in eu_table["cn8"]]
eu_table = eu_table.sort_values("total_2025", ascending=False)
if eu_table["product"].isna().any():
    raise SystemExit("An English name is missing for a product in the Through the EU table")

# Inside products (notebook 03): the exposed links
links = read("final_sweden_input_exposure.csv")
exposed = links[links["result"] == "Exposed"].copy()
exposed["status"] = "Exposed"
exposed.loc[exposed["shown_as"] == "Exposed, not confirmed", "status"] = "Not confirmed"
exposed.loc[exposed["evidence"].fillna("") == "Weak", "status"] = "Weak evidence"
inside = pd.DataFrame({"link": exposed["product"] + ": " + exposed["input"].map(SHORT_INPUT),
                       "short": exposed["product"].replace(SHORT_PRODUCT) + ": " + exposed["input"].map(SHORT_INPUT),
                       "product": exposed["product"], "input": exposed["input"],
                       **{f"pct_{y}": exposed[str(y)] for y in YEARS},
                       "china_pct": exposed["CN"], "us_pct": exposed["US"],
                       "main_seller": exposed["main_seller"], "status": exposed["status"],
                       "replaceable": exposed["verdict"], "share_needed": exposed["share_needed"]})

# Which country the risk comes from: one country if it alone is above 50%. Only the China and US shares are saved,
# so two largest countries cannot be named reliably; stop instead of guessing if neither is above 50%.
shares = inside[["china_pct", "us_pct"]].rename(columns={"china_pct": "China", "us_pct": "US"})
if (shares.max(axis=1) <= 50).any():
    raise SystemExit("A link has no single risk country above 50%. Save all risk countries' shares in notebook 03 first.")
inside["risk_from"] = shares.idxmax(axis=1)

# Full table: the exposed links and the new one
shown = links[links["result"].isin(["Exposed", "New"])]
inside_table = pd.DataFrame({"input": shown["input"], "product": shown["product"], "status": shown["result"],
                             "china": shown["CN"], "us": shown["US"], "pct_2021": shown["2021"], "pct_2025": shown["2025"],
                             "checks": np.select([shown["evidence"].fillna("") == "Weak", shown["result_made"] == "Too little left to test"],
                                                 ["Weak evidence", "Not confirmed"], "Confirmed"),
                             "replaceable": shown["verdict"]})
if (inside_table[["china", "us"]].max(axis=1) <= 50).any():
    raise SystemExit("A link in the full table has no single risk country above 50%.")
inside_table["risk_country"] = np.where(inside_table["china"] > inside_table["us"], "China", "United States")
inside_table = inside_table.sort_values("pct_2025", ascending=False)

# Lithium-ion batteries: 2025 views and the yearly shares from notebook 02
battery = pd.DataFrame([
    {"view": "Direct", "notebook": "01", "pct": all_products.loc[BATTERY, "direct_pct"]},
    {"view": "Including other EU countries", "notebook": "02", "pct": all_products.loc[BATTERY, "total_pct"]},
    {"view": "Batteries in electric trucks", "notebook": "03",
     "pct": inside.loc[(inside["product"] == "Electric trucks") & (inside["input"] == "Lithium-ion batteries"), "pct_2025"].item()}])
battery_years = pd.DataFrame({"year": YEARS,
                              "direct": [by_year.loc[BATTERY, f"direct_pct_{y}"] for y in YEARS],
                              "total": [by_year.loc[BATTERY, f"total_pct_{y}"] for y in YEARS]})

headline = {"import_dependent": dependent, "particularly_vulnerable": particularly,
            "pass_strict_test": int(tested["passes_strict_test"].sum()), "final_list": len(final20),
            "exposed_links": len(inside), "pass_every_check": int((inside["status"] == "Exposed").sum())}

# The numbers must match the notebooks and the README
check("import dependent", headline["import_dependent"], 852)
check("particularly vulnerable", headline["particularly_vulnerable"], 49)
check("passing the strict test", headline["pass_strict_test"], 38)
check("final list", headline["final_list"], 20)
check("exposed links", headline["exposed_links"], 11)
check("links passing every check", headline["pass_every_check"], 8)
check("batteries, rounded", [round(p) for p in battery["pct"]], [65, 88, 76])
check("batteries 2025 in both files", [round(battery_years["direct"].iloc[-1], 6), round(battery_years["total"].iloc[-1], 6)],
      [round(battery["pct"].iloc[0], 6), round(battery["pct"].iloc[1], 6)])
check("first year above 50% including other EU countries", int(battery_years.loc[battery_years["total"] > 50, "year"].min()), 2022)
check("first year above 50% directly", int(battery_years.loc[battery_years["direct"] > 50, "year"].min()), 2024)
check("rows in the direct top 20", len(direct), 20)
check("tested products with yearly shares", int(tested["total_2025"].notna().sum()), 43)
check("direct table: established, new, rising", [int((direct_all["status"] == s).sum()) for s in ("Established", "New", "Rising")], [49, 11, 20])
saved_2025 = top20.set_index("cn8")["pct_of_supply"]
check("2025 shares equal the saved top 20", bool(((direct_all.set_index("cn8").loc[saved_2025.index, "pct_2025"] - saved_2025).abs() < 1e-9).all()), True)
check("batteries 2021, direct table vs Overview line", bool(abs(direct_all.set_index("cn8").loc[BATTERY, "pct_2021"] - battery_years["direct"].iloc[0]) < 0.01), True)
check("rows in the Through the EU table", len(eu_table), 47)
check("rows in the Inside products table", [len(inside_table), int((inside_table["status"] == "New").sum())], [12, 1])
check("longest chart name", max(map(len, list(direct["short"].head(10)) + list(indirect["product"]) + list(inside["short"]))) <= 32, True)

OUT.mkdir(parents=True, exist_ok=True)
pd.Series(headline).rename("value").to_csv(OUT / "headline.csv", index_label="name")
battery.to_csv(OUT / "battery.csv", index=False)
battery_years.to_csv(OUT / "battery_years.csv", index=False)
direct.to_csv(OUT / "direct_top20.csv", index=False)
indirect.to_csv(OUT / "indirect_final20.csv", index=False)
tested.to_csv(OUT / "indirect_tested43.csv", index=False)
inside.to_csv(OUT / "inside_links.csv", index=False)
direct_all.to_csv(OUT / "direct_all80.csv", index=False)
eu_table.to_csv(OUT / "indirect_table47.csv", index=False)
inside_table.to_csv(OUT / "inside_table12.csv", index=False)
risk.to_csv(OUT / "risk_countries.csv", index=False)
print(f"Saved {len(list(OUT.glob('*.csv')))} files in {OUT.relative_to(ROOT)}. All checks passed.")
