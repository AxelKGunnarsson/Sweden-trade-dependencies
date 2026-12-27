# Sweden's trade dependencies: direct, indirect and hidden inside products

When Sweden buys a product from another EU country, import data mostly shows where it was bought, not where it or its parts were made. A battery bought from Germany can be made in China, and a truck made in Germany can contain a Chinese magnet. This project looks for both.

In June 2026 the National Board of Trade Sweden (Kommerskollegium) mapped Sweden's direct import dependencies ([Strategic Dependencies in Swedish Imports](https://www.kommerskollegium.se/en/analyses-and-seminars/published/report/2026/strategic-dependencies-in-swedish-imports/)). The report notes that indirect dependencies are not covered and calls for better tools to capture them. I first replicate its method with public data, and then extend it in two steps.

This is an independent project, not connected to the agency.

**[Open the dashboard](https://sweden-trade-dependencies.streamlit.app/)**: it summarises the results of all three notebooks in charts and tables. If it is asleep, press the button to wake it up.

## Main results

- **Direct imports (notebook 01).** 852 products are import dependent, compared with 818 in the report: a few suppliers outside the EU provide more than half of Sweden's supply. 49 of them (report: 47) are also strategic, have few exporters in the world and come mostly from risk countries.
- **Through other EU countries (notebook 02).** 38 strategic products look safe in the direct data, but more than 50% of Sweden's supply comes from risk countries once goods bought through other EU countries are counted. I highlight 20 of them, including laptops, monitors, solar panels, drones and magnets.
- **Inside products (notebook 03).** The EU countries that sell Sweden electric trucks, vehicle traction motors and circulation pumps get 85–91% of their magnets from risk countries, mostly China. Batteries in electric trucks (76%), magnesium in aluminium sheets (79% alloyed, 70% pure), manganese in stainless steel (73%) and cortisone in medicines (90%) show the same pattern.
- **Replacement.** For magnets, batteries and magnesium, the EU's purchases from China equal 134–231% of what other countries outside the EU export, not counting risk countries. With the US included it is 125–223%, so other countries could not replace China today. Manganese is borderline (107%, or 103% with the US).

## One product, three views: lithium-ion batteries, 2025

| View | Notebook | Result |
|---|---|---|
| Direct | 01 | 65% of Sweden's supply comes directly from risk countries |
| Through other EU countries | 02 | 88% when batteries bought through other EU countries are included |
| Inside products | 03 | The EU countries that sell Sweden electric trucks depend on risk countries for 76% of their batteries |

The first two describe Sweden's own supply, and 88% includes the 65%. The third measures something different, the battery supply of the countries that make the trucks Sweden buys, so the three must not be added.

## The three notebooks

| Notebook | Question | Method | Main result |
|---|---|---|---|
| [01 Direct dependencies](notebooks/01_direct_dependencies.ipynb) | Which goods does Sweden get from a few suppliers outside the EU, and which are strategic and vulnerable? | The report's four steps with SCB data: concentrated non-EU suppliers and more than 50% of supply from outside the EU; a strategic product; concentrated world exports; more than 50% of non-EU imports from risk countries | 852 import dependent (report 818), 49 particularly vulnerable (report 47). The strategic step differs more, 228 against 323, because the report's exact lists are not published; I use CEPII GeoDep and two EU lists |
| [02 Indirect dependencies](notebooks/02_indirect.ipynb) | Which products look safe in 01 but depend on risk countries through other EU countries? | Goods sent from each EU country are traced back to where that country buys them (Eurostat), through all EU countries. In the strict test, an EU country's supply is at least what other EU countries report buying from it, so goods its own records cannot explain count as unknown origin, not as risk | 38 products pass all tests, 20 of them on my final list |
| [03 Inputs inside products](notebooks/03_embedded_inputs.ipynb) | Which products bought from EU countries are exposed to inputs from risk countries? | A full search of all 2,851 strategic products finds inputs that EU countries get mostly from one risk country. AIPNET suggests which products they could go into; I choose the links, and every link needs a published source. A made-or-sold-on test gives less weight to EU countries that mostly resell imports | 11 exposed links, 8 of which pass every check. Magnets are the clearest case |

**Batteries in notebook 01.** The report counts lithium-ion batteries as a lasting dependency. In my data they only pass in 2024 and 2025: in 2021–2023 the non-EU share of supply is 25–40%, below the 50% limit, as more batteries were registered as goods from EU countries, mainly Finland.

**Notebook 02's final list.** A first screen finds 160 products. 43 of them pass the reliability checks and hold over several years, and 38 of those also pass the strict test. I highlight 20, chosen by hand, where a shortage would hurt industry, energy, health, defence or communications. The full list, with reasons, is [here](data/results/established_hidden_strict_test.csv).

**Terms.** *Supply* is imports plus Swedish production. *HHI* (Herfindahl–Hirschman index) is the sum of suppliers' squared market shares: 1 with one supplier, near 0 with many. A *link* is a product and an input that may be inside it. An *Exposed* link is above 50% in 2025 and in at least two of 2021–2024.

## Chart

![Inputs from risk countries inside products Sweden buys from the EU](data/results/final_sweden_input_exposure.png)

*Top: a product Sweden buys from EU countries and an input that may be inside it. Dots show the selling countries' share of the input from risk countries, 2021 (hollow) and 2025 (filled). Bottom: EU purchases from the main supplier as a share of the exports of other countries outside the EU, not counting risk countries (by weight, 2024). Above 100%, others cannot replace it today. Not confirmed means that too little was left in the made-or-sold-on test. Weak evidence is explained in notebook 03.*

## What this cannot show

- **Exposure, not proof:** where Sweden may be exposed, not how much. Trade data cannot show whether a given motor contains a Chinese magnet.
- **Risk countries:** I use 8. The report names China, the United States, Russia, Afghanistan and Venezuela. I added Belarus, Iran and North Korea, because they are under EU sanctions, which is one of the report's criteria. The report uses 31 countries in total but does not list them all.
- Confidential Swedish production counts as zero in notebook 01, so some dependencies may be overstated.
- Notebook 02 assumes that each EU country sells on the same mix as it buys.
- AIPNET is made with AI and only used to find candidates. The final links are my own judgement.
- Inputs that EU countries make and use at home are not visible, so reliance can be too high.
- Limits such as 50% and 25% are choices. Other limits would give other lists.
- Replaceability compares with today's exports, not with what countries could produce.
- 2025 data can still be revised.

## Next steps

- Test the results against a real shock, for example with an event study or difference-in-differences.
- Look for alternative suppliers.
- Update the dashboard with new monthly data.

## How to run it

Raw data is not included. The code downloads it from Statistics Sweden (SCB), Eurostat and UN Comtrade and saves it in `data/raw` for reuse.

1. Python 3.11: `pip install -r requirements.txt`.
2. Save `geodep_M_hs22.csv` from the [GeoDep page](https://cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=41) in `data/`.
3. AIPNET: the file is not included. Request it at https://aipnet.io/data/ and save `AIPNET_Data_Pack_20241204.xlsx` in `data/reference/aipnet/`. It is available for academic and research use, and commercial use needs permission.
4. Run notebooks 01, 02 and 03 in order.

The checks in the notebooks use data downloaded in December 2026. If the statistics have been revised since then, some checks can fail.

## Data and sources

| Data | Used for |
|---|---|
| SCB Statistical Database (TAB1650, TAB1663, TAB1651, TAB6084) | Swedish imports by country of origin and of dispatch, and Swedish production |
| [Eurostat Comext (DS-045409)](https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data/DS-045409) | Every EU country's trade by partner |
| [UN Comtrade](https://comtradeplus.un.org) | World exports, to see who could replace the main supplier |
| [CEPII GeoDep](https://cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=41) | Strategic sectors and world export concentration |
| EU lists: semiconductors (JRC 2025) and advanced technologies (ATI) | Strategic products |
| AIPNET | Candidate input links |

Each input link's source is in [docs/SOURCES.md](docs/SOURCES.md).

GeoDep: Lefebvre, K. and Wibaux, P. (2026). [GeoDep: a database of trade dependencies](https://ife.eco/ofce/wp/2026/16/v0/). IFE Working Paper 2026-16. Licence: Creative Commons BY-NC-SA.

AIPNET: Fetzer, T., Lambert, P. J., Feld, B. and Garg, P. (2024). *AI-Generated Production Networks: Measurement and Applications to Global Trade*. CESifo Working Paper 11497. [Paper](https://www.ifo.de/DocDL/cesifo1_wp11497.pdf) · [Data](https://aipnet.io/data/).

Some result files contain values from GeoDep and are shared under the same licence, Creative Commons BY-NC-SA. The AIPNET data is not included.
