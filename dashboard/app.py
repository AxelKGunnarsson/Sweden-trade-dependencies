"""Sweden's trade dependencies. Shows saved results only; run dashboard/prepare_data.py first.

Start from the project folder:  streamlit run dashboard/app.py
Each tab is one function, so more tabs can be added to TABS at the bottom.
"""
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

DATA = Path(__file__).resolve().parent.parent / "data" / "dashboard"
DIRECT, THROUGH_EU, INSIDE, INSIDE_LIGHT = "#257de0", "#f47230", "#00b894", "#9fe3d2"
GREY, DARK_GREY, TEXT, GRID = "#8a8984", "#55554f", "#31333f", "#e6e6e6"
TICKS = [0, 25, 50, 75, 100]

st.set_page_config(page_title="Sweden's trade dependencies", layout="centered")


@st.cache_data
def load(name):
    return pd.read_csv(DATA / f"{name}.csv", dtype={"cn8": str, "notebook": str})


# ---------------------------------------------------------------------------------------------
# Chart helpers
# ---------------------------------------------------------------------------------------------
def percent_axis(field, title, domain_max=112):
    """0-100% axis with light gridlines. The scale goes a little past 100 so the labels after the bars fit."""
    return alt.X(f"{field}:Q", title=title, scale=alt.Scale(domain=[0, domain_max]),
                 axis=alt.Axis(values=TICKS, labelExpr="datum.value + '%'", grid=True, gridColor=GRID))


def finish(chart, height):
    """Same look for every chart: no box, dark grey text, legend below."""
    return chart.properties(height=height, padding={"top": 18, "left": 5, "right": 5, "bottom": 5},
                            autosize=alt.AutoSizeParams(type="fit-x", contains="padding")) \
        .configure_view(strokeWidth=0) \
        .configure_axis(labelColor=TEXT, titleColor=TEXT, domainColor="#bbbbbb", labelFontSize=12, titleFontSize=12) \
        .configure_legend(labelColor=TEXT, labelFontSize=12, labelLimit=400, orient="bottom", direction="vertical",
                          title=None, symbolStrokeWidth=1.5)


def bar_chart(df, colors, x_title, tooltip, compare=False, domain_max=112):
    """Horizontal bars, stacked if a row has several segments.

    df needs: name (one line), value, segment, order, end (bar end), y2021 (may be empty) and the tooltip fields.
    With compare=True a hollow grey circle shows 2021."""
    order = list(dict.fromkeys(df["name"]))
    y = alt.Y("name:N", sort=order, title=None, axis=alt.Axis(ticks=False, domain=False, labelLimit=240, labelOverlap=False))
    bars = alt.Chart(df).mark_bar(height=18).encode(
        y=y, x=percent_axis("value", x_title, domain_max), order=alt.Order("order:Q"), tooltip=tooltip,
        color=alt.Color("segment:N", scale=alt.Scale(domain=list(colors), range=list(colors.values())),
                        legend=alt.Legend() if len(colors) > 1 else None))
    rows = df.drop_duplicates("name").copy()
    rows["label_at"] = rows[["end", "y2021"]].max(axis=1) if compare else rows["end"]
    rows["label"] = [f"{v:.0f}%" + (f", {c}" if c else "") for v, c in
                     zip(rows["end"], rows["country_label"] if "country_label" in rows else [""] * len(rows))]
    dx = 10 if compare else 6
    halo = alt.Chart(rows).mark_text(align="left", dx=dx, fontSize=12, stroke="white", strokeWidth=4, strokeJoin="round").encode(
        y=y, x=percent_axis("label_at", x_title, domain_max), text="label:N")
    labels = alt.Chart(rows).mark_text(align="left", dx=dx, fontSize=12, color=TEXT).encode(
        y=y, x=percent_axis("label_at", x_title, domain_max), text="label:N", tooltip=tooltip)
    fifty = pd.DataFrame({"value": [50], "t": ["50%"]})
    line = alt.Chart(fifty).mark_rule(strokeDash=[4, 3], color=GREY, strokeWidth=1).encode(x=percent_axis("value", x_title, domain_max))
    line_label = alt.Chart(fifty).mark_text(align="left", dx=3, baseline="bottom", fontSize=11, color=TEXT).encode(
        x=percent_axis("value", x_title, domain_max), y=alt.value(-4), text="t:N")
    layers = [bars, line, halo, labels, line_label]
    if compare:
        points = rows.dropna(subset=["y2021"]).assign(marker="2021")
        layers.append(alt.Chart(points).mark_point(filled=False, color=DARK_GREY, size=70, strokeWidth=1.8).encode(
            y=y, x=percent_axis("y2021", x_title, domain_max),
            shape=alt.Shape("marker:N", scale=alt.Scale(domain=["2021"], range=["circle"]), legend=alt.Legend()),
            tooltip=[alt.Tooltip("full:N", title="Product"), alt.Tooltip("y2021:Q", title="2021 %", format=".1f")]))
    return finish(alt.layer(*layers), 30 * len(order))


TABLE_STYLE = """<style>
div.full-wrap {width: 100%; overflow-x: auto;}
table.full {width: 100%; border-collapse: collapse; font-size: 0.76rem; color: #31333f; table-layout: auto;}
table.full th {text-align: left; font-weight: 600; border-bottom: 1px solid #ccc; padding: 4px 6px; vertical-align: bottom;}
table.full td {border-bottom: 1px solid #eee; padding: 4px 6px; vertical-align: top; overflow-wrap: normal; word-break: normal; hyphens: none;}
table.full td.num {text-align: right; white-space: nowrap;}
table.full th.num {text-align: right;}
table.full td.long {min-width: 13rem;}
</style>"""


def table(df, columns, unit):
    """The full table in a closed expander below the chart. Plain HTML, so it uses the full width and long text wraps.

    columns maps a column to (short header, kind), where kind is "text", "long" (long text, kept wide enough to read),
    "pct" (whole percent) or "sek" (SEK million)."""
    css = {"pct": "num", "sek": "num", "long": "long", "text": ""}
    def cell(value, kind):
        if pd.isna(value) or value == "":
            return ""
        return f"{value:,.0f}" if kind in ("pct", "sek") else str(value)
    head = "".join(f'<th class="{css[k]}">{h}</th>' for h, k in columns.values())
    body = "".join("<tr>" + "".join(f'<td class="{css[k]}">{cell(row[c], k)}</td>'
                                    for c, (h, k) in columns.items()) + "</tr>" for _, row in df.iterrows())
    with st.expander(f"Full table ({len(df)} {unit})"):
        st.markdown(TABLE_STYLE + f'<div class="full-wrap"><table class="full"><thead><tr>{head}</tr></thead>'
                    f'<tbody>{body}</tbody></table></div>',
                    unsafe_allow_html=True)


# ---------------------------------------------------------------------------------------------
# Tabs
# ---------------------------------------------------------------------------------------------
def overview_tab():
    headline = load("headline").set_index("name")["value"]
    direct = load("direct_top20")
    largest = direct[direct["status"] == "Established"].head(3)["short"]
    cards = [(headline["particularly_vulnerable"], "products", "Bought directly from risk countries",
              ", ".join([largest.iloc[0]] + [n[0].lower() + n[1:] for n in largest.iloc[1:]])),
             (headline["pass_strict_test"], "products", "Reach Sweden through other EU countries",
              "Laptops, solar panels, magnets"),
             (headline["exposed_links"], "links", "Inputs that may be inside EU products",
              "Magnets in electric trucks, batteries in electric trucks, magnesium in aluminium sheets")]
    for column, (number, unit, line, examples) in zip(st.columns(3), cards):
        with column.container(border=True, height=270):
            st.metric(label=unit, value=int(number))
            st.markdown(f"**{line}**")
            st.caption(examples)
    st.caption("The numbers measure different things and should not be added together.")

    years = load("battery_years")
    st.markdown("**Including other EU countries, batteries passed 50% in 2022. The direct numbers passed it in 2024.**")
    series = {"direct": "Direct from risk countries", "total": "Including other EU countries"}
    long = years.melt(id_vars="year", value_vars=list(series), var_name="key", value_name="value")
    long["series"] = long["key"].map(series)
    long["exact"] = long["value"].round(1)
    color = alt.Color("series:N", scale=alt.Scale(domain=list(series.values()), range=[DIRECT, THROUGH_EU]), legend=None)
    x = alt.X("year:O", title=None, axis=alt.Axis(labelAngle=0, ticks=False, domainColor="#bbbbbb"))
    y = alt.Y("value:Q", title="% of Sweden's supply from risk countries", scale=alt.Scale(domain=[0, 100]),
              axis=alt.Axis(values=TICKS, labelExpr="datum.value + '%'", gridColor=GRID))
    tooltip = [alt.Tooltip("series:N", title="Series"), alt.Tooltip("year:O", title="Year"),
               alt.Tooltip("exact:Q", title="%", format=".1f")]
    lines = alt.Chart(long).mark_line(strokeWidth=2.5).encode(x=x, y=y, color=color)
    points = alt.Chart(long).mark_point(filled=True, size=45).encode(x=x, y=y, color=color, tooltip=tooltip)
    end = long[long["year"] == long["year"].max()].copy()
    end["label"] = [f"{'Direct' if k == 'direct' else s}: {v:.0f}%" for k, s, v in zip(end["key"], end["series"], end["value"])]
    end_labels = alt.layer(*[alt.Chart(end[end["key"] == key]).mark_text(align="right", dy=dy, fontSize=12, color=TEXT)
                             .encode(x=x, y=y, text="label:N") for key, dy in (("direct", 16), ("total", -12))])
    fifty = alt.Chart(pd.DataFrame({"value": [50]})).mark_rule(strokeDash=[4, 3], color=GREY, strokeWidth=1).encode(y="value:Q")
    fifty_label = alt.Chart(pd.DataFrame({"value": [50], "year": [2021], "t": ["50%"]})).mark_text(
        align="left", dx=-28, dy=-6, fontSize=11, color=TEXT).encode(x=x, y="value:Q", text="t:N")
    st.altair_chart(finish(alt.layer(fifty, lines, points, end_labels, fifty_label), 260), width="stretch")

    st.markdown(
        "- Looking only at direct imports misses products that come through other EU countries.\n"
        "- Magnets are the clearest case inside products: the countries that sell Sweden electric trucks, vehicle "
        "motors and circulation pumps depend on risk countries for 85-91% of their magnets.\n"
        "- For magnets, batteries and magnesium, other countries do not export enough today to replace China.")


def direct_tab():
    d = load("direct_top20")
    all80 = load("direct_all80")
    st.write("The 10 particularly vulnerable products with the largest imports from risk countries in 2025. "
             "The list also includes new and rising dependencies, such as batteries.")
    compare = st.toggle("Compare with 2021", value=False, key="compare_direct")
    top = d.head(10).assign(name=lambda x: x["short"], full=lambda x: x["product"], value=lambda x: x["pct_of_supply"],
                            segment="Direct", order=0, end=lambda x: x["pct_of_supply"],
                            y2021=lambda x: x["cn8"].map(all80.set_index("cn8")["pct_2021"]),
                            exact=lambda x: x["pct_of_supply"].round(1), sek_bn=lambda x: (x["msek_from_risk"] / 1000).round(2))
    tooltip = [alt.Tooltip("full:N", title="Product"), alt.Tooltip("exact:Q", title="% of supply, 2025"),
               alt.Tooltip("country:N", title="Main risk country"), alt.Tooltip("sek_bn:Q", title="SEK bn from risk countries")]
    st.altair_chart(bar_chart(top, {"Direct": DIRECT}, "% of Sweden's supply from risk countries, 2025", tooltip, compare),
                    width="stretch")
    table(all80.sort_values("msek_from_risk", ascending=False),
          {"product": ("Product", "text"), "status": ("Status", "text"), "country": ("Risk country", "text"),
           "msek_from_risk": ("SEK m from risk, 2025", "sek"), "pct_2021": ("% of supply 2021", "pct"),
           "pct_2025": ("% of supply 2025", "pct")}, "products")


def through_eu_tab():
    e = load("indirect_final20").sort_values("total_pct", ascending=False)
    st.write("Products that look safe in the direct data, but where more than 50% of Sweden's supply comes from risk "
             "countries once goods bought through other EU countries are counted. I highlight these 20 of the 38 that pass all tests.")
    compare = st.toggle("Compare with 2021", value=False, key="compare_eu")
    common = dict(name=e["product"], full=e["product"], end=e["total_pct"], y2021=e["total_2021"],
                  direct=e["direct_pct"].round(1), total=e["total_pct"].round(1))
    long = pd.concat([e.assign(**common, segment="Direct", value=e["direct_pct"], order=0),
                      e.assign(**common, segment="Through other EU countries", value=e["total_pct"] - e["direct_pct"], order=1)])
    tooltip = [alt.Tooltip("full:N", title="Product"), alt.Tooltip("direct:Q", title="Direct %, 2025"),
               alt.Tooltip("total:Q", title="Total %, 2025"), alt.Tooltip("route:N", title="Main route")]
    st.altair_chart(bar_chart(long, {"Direct": DIRECT, "Through other EU countries": THROUGH_EU},
                              "% of Sweden's supply from risk countries, 2025", tooltip, compare), width="stretch")
    table(load("indirect_table47").sort_values("total_2025", ascending=False),
          {"product": ("Product", "text"), "status": ("Status", "text"), "risk_country": ("Risk country", "text"),
           "route": ("Route", "text"), "direct_2025": ("Direct % 2025", "pct"), "total_2021": ("Total % 2021", "pct"),
           "total_2025": ("Total % 2025", "pct"), "strict_test": ("Strict test", "text")}, "products")


def inside_tab():
    i = load("inside_links").sort_values("pct_2025", ascending=False)
    st.write("Links where the EU countries that sell the product to Sweden get more than 50% of the input from risk "
             "countries, in 2025 and earlier years. A link is a product and an input that may be inside it.")
    compare = st.toggle("Compare with 2021", value=False, key="compare_inside")
    weak = "Not confirmed or weak evidence"
    i = i.assign(name=i["short"], full=i["link"], value=i["pct_2025"], order=0, end=i["pct_2025"], y2021=i["pct_2021"],
                 segment=i["status"].map(lambda s: "Passes every check" if s == "Exposed" else weak),
                 exact=i["pct_2025"].round(1), country_label=i["risk_from"])
    tooltip = [alt.Tooltip("full:N", title="Link"), alt.Tooltip("exact:Q", title="% from risk countries, 2025"),
               alt.Tooltip("risk_from:N", title="Risk from"), alt.Tooltip("status:N", title="Status"),
               alt.Tooltip("main_seller:N", title="Main seller to Sweden")]
    st.altair_chart(bar_chart(i, {"Passes every check": INSIDE, weak: INSIDE_LIGHT},
                              "% of the input from risk countries, 2025", tooltip, compare, domain_max=125), width="stretch")
    table(load("inside_table12").sort_values("pct_2025", ascending=False),
          {"input": ("Input", "text"), "product": ("Product", "text"), "status": ("Status", "text"),
           "risk_country": ("Risk country", "text"), "pct_2021": ("% 2021", "pct"), "pct_2025": ("% 2025", "pct"),
           "checks": ("Checks", "text"), "replaceable": ("Others can replace?", "text")}, "links")


def about_tab():
    st.markdown("""
#### About this project
This is a small project based on public data. It shows examples of dependencies, not all of them. Many are probably
still not visible here, especially inside products.

#### Three methods
- **Direct:** replicates the National Board of Trade's method with SCB data. A product is import dependent when a few
  suppliers outside the EU provide more than half of Sweden's supply. Particularly vulnerable products are also strategic,
  have few exporters in the world and come mostly from risk countries.
- **Through the EU:** goods sent from each EU country are traced back to where that country buys them (Eurostat). A strict
  test checks that each country's supply is at least what the other EU countries report buying from it.
- **Inside products:** a search of all 2,851 strategic products finds inputs that EU countries get mostly from one risk
  country. A made-or-sold-on test gives less weight to countries that mostly resell imports.

#### How the products and inputs were chosen
The inputs inside products are a selection. I tested 34 links between an input and a product, and 11 of them are
exposed. Most products and inputs were not tested, so these are not the only ones.

I chose the links myself, and each one is based on published information. I also used AIPNET, a database made with AI
that suggests which inputs can go into which products. I used it for ideas, not as proof.

#### Risk countries
I use 8 risk countries. A country is a risk if its exports to the EU could be cut off for political reasons. China and
the United States are included because they restrict exports of important goods. Russia, Belarus, Iran, North Korea,
Afghanistan and Venezuela are included because they are under EU sanctions. The EU still buys some goods from sanctioned
countries, and that trade could also stop. The list is my own choice, but China and the United States matter most by
far. They are the main suppliers of 41 of the 43 most vulnerable products I find in direct imports above SEK 10 million,
and those 41 make up more than 99% of the import value.

#### Terms
- **Established:** passes the limits in 2025 and in at least two of 2021-2024 (the report's definition).
- **New:** passes in 2025 and 2024, but not in enough earlier years.
- **Rising:** exposure (top supplier's share times the non-EU share of supply) is at least 0.3 in 2024-25 and has
  risen by at least 0.2 since 2021-22.
- **Exposed:** a link that is above 50% in 2025 and in at least two of 2021-2024.

#### Years
Results are for 2025, with history for 2021-2025. Replaceability uses world exports in 2024.

#### Limits of public data
Public data has gaps, and they affect the results. For goods bought from other EU countries, it shows where they were
sent from, not where they were made. It does not show what is inside a specific product or which inputs a company uses.
Product codes are also broad, and some figures are confidential.

#### What this cannot show
- How much Sweden is exposed. It only shows where.
- Confidential Swedish production counts as zero, so some direct dependencies may be overstated.
- The EU results assume that each EU country sells on the same mix as it buys.
- Inputs that EU countries make and use at home are not visible.
- Limits such as 50% and 25% are choices. Other limits would give other lists.
- Replaceability compares with today's exports, not with what countries could produce.
- 2025 data can still be revised.
""")


TABS = {"Overview": overview_tab, "Direct": direct_tab, "Through the EU": through_eu_tab,
        "Inside products": inside_tab, "About": about_tab}

st.title("Sweden's trade dependencies")
st.write("When Sweden buys a product from another EU country, import data mostly shows where it was bought, "
         "not where it or its parts were made.")
for tab, show in zip(st.tabs(list(TABS)), TABS.values()):
    with tab:
        show()
