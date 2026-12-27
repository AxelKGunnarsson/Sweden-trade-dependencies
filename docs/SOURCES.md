# Sources for the input links

Notebook 03 looks at Chinese and other risk-country inputs *inside* products that Sweden buys from EU countries. It rests on two kinds of claims:

| Claim | Example | Where the evidence comes from |
|---|---|---|
| The input is used in the product | Magnets are used in electric motors | The sources on this page |
| The producing country depends on a risk country for the input | Germany buys its magnets from China | My own calculation from Eurostat trade data |

The table the code reads is [`data/reference/final_links.csv`](../data/reference/final_links.csv). It has 36 links between 16 product groups and 30 inputs. 34 links are used in the ranking.

## How the links were chosen

1. **First table (24 links).** I chose large product groups by judgement and looked for their critical inputs.
2. **Full search (12 links).** To see what I had missed, I calculated the reliance for all 2,851 strategic products. I kept inputs that got more than 50% from one single country in 2025 and in at least two of the years 2021-2024. AIPNET suggested what they go into, and I kept the links that made sense and had a source. Magnesium, compressors and phone parts were matched by hand, because AIPNET missed those links.

The last choice in step 2 is still my own judgement. The column `found_by` shows where each link comes from.

## How strong is each link?

| Strength | Meaning | Used in the ranking? |
|---|---|---|
| **Strong** | An official or independent source says directly that the input is used in the product | Yes |
| **Medium** | The source is an industry group or a magazine, or it covers the link less directly | Yes |
| **Weak** | The source does not name the exact input or product | **No** |

**Rule: no good source, no result.** Weak links stay in the table so that readers can see what was considered.

A link shows *exposure*, not proof. It does not show that a particular motor bought by Sweden contains a Chinese magnet.

## Links by product group

### Electric motors (HS 8501)

**Metal magnets** (`850511`) · Strong

- **What the source says:** Rare earths are used in the permanent magnets of traction motors, and this motor type is expected to stay the preferred one.
- **Limits:** Vehicle motors. Many ordinary industrial motors have no permanent magnets.
- **Source:** [Carrara, S. et al. (2023). Supply chain analysis and material demand forecast in strategic technologies and sectors in the EU: a foresight study. European Commission, Joint Research Centre, JRC132889. doi:10.2760/386650](https://single-market-economy.ec.europa.eu/document/download/a5a7b598-6542-42c3-9b32-ba98b6a959f8_en)
- **Also:** [International Energy Agency (2026). Rare Earth Elements: Pathways to secure and diversified supply chains. Revised version, May 2026](https://iea.blob.core.windows.net/assets/88d2b060-4c5b-46cc-8727-c60576cb937d/RareearthelementsPathwaystosecureanddiversifiedsupplychains.pdf)

### Trucks and vans (HS 8704)

**Lithium-ion batteries** (`850760`) · Strong

- **What the source says:** Lithium-ion batteries are used in medium and heavy trucks as well as cars.
- **Limits:** Electric and plug-in vehicles only. Most trucks are still diesel.
- **Source:** [Carrara, S. et al. (2023). Supply chain analysis and material demand forecast in strategic technologies and sectors in the EU: a foresight study. European Commission, Joint Research Centre, JRC132889. doi:10.2760/386650](https://single-market-economy.ec.europa.eu/document/download/a5a7b598-6542-42c3-9b32-ba98b6a959f8_en)

**Metal magnets** (`850511`) · Medium

- **What the source says:** An electric vehicle motor needs roughly 2 to 4 kg of rare earth magnets. Trucks and buses are among the affected products.
- **Limits:** Electric vehicles only. The weight is given for electric vehicles in general, not trucks.
- **Source:** [International Energy Agency (2026). Rare Earth Elements: Pathways to secure and diversified supply chains. Revised version, May 2026](https://iea.blob.core.windows.net/assets/88d2b060-4c5b-46cc-8727-c60576cb937d/RareearthelementsPathwaystosecureanddiversifiedsupplychains.pdf)
- **Also:** [Carrara, S. et al. (2023). Supply chain analysis and material demand forecast in strategic technologies and sectors in the EU: a foresight study. European Commission, Joint Research Centre, JRC132889. doi:10.2760/386650](https://single-market-economy.ec.europa.eu/document/download/a5a7b598-6542-42c3-9b32-ba98b6a959f8_en)

### Batteries (HS 8507)

**Artificial graphite** (`380110`) · Strong

- **What the source says:** Battery anodes use graphite, both natural and synthetic, and 93% of this material was processed in China (2020 capacity).
- **Limits:** The code also covers graphite for other uses, such as steel furnaces.
- **Source:** [Carrara, S. et al. (2023). Supply chain analysis and material demand forecast in strategic technologies and sectors in the EU: a foresight study. European Commission, Joint Research Centre, JRC132889. doi:10.2760/386650](https://single-market-economy.ec.europa.eu/document/download/a5a7b598-6542-42c3-9b32-ba98b6a959f8_en)

**Natural graphite** (`250410`) · Strong

- **What the source says:** Battery anodes use graphite, both natural and synthetic, and 93% of this material was processed in China (2020 capacity).
- **Limits:** The code also covers graphite for other uses, such as heat-resistant linings.
- **Source:** [Carrara, S. et al. (2023). Supply chain analysis and material demand forecast in strategic technologies and sectors in the EU: a foresight study. European Commission, Joint Research Centre, JRC132889. doi:10.2760/386650](https://single-market-economy.ec.europa.eu/document/download/a5a7b598-6542-42c3-9b32-ba98b6a959f8_en)

**Lithium hydroxide** (`282520`) · Medium

- **What the source says:** Refined lithium is a battery material, and China held 69% of refining capacity in 2020.
- **Limits:** The report says refined lithium. It does not name this compound.
- **Source:** [Carrara, S. et al. (2023). Supply chain analysis and material demand forecast in strategic technologies and sectors in the EU: a foresight study. European Commission, Joint Research Centre, JRC132889. doi:10.2760/386650](https://single-market-economy.ec.europa.eu/document/download/a5a7b598-6542-42c3-9b32-ba98b6a959f8_en)

**Lithium carbonate** (`283691`) · Medium

- **What the source says:** Refined lithium is a battery material, and China held 69% of refining capacity in 2020.
- **Limits:** The report says refined lithium. It does not name this compound.
- **Source:** [Carrara, S. et al. (2023). Supply chain analysis and material demand forecast in strategic technologies and sectors in the EU: a foresight study. European Commission, Joint Research Centre, JRC132889. doi:10.2760/386650](https://single-market-economy.ec.europa.eu/document/download/a5a7b598-6542-42c3-9b32-ba98b6a959f8_en)

### Transformers and converters (HS 8504)

**Transformer steel, wide** (`722511`) · Strong

- **What the source says:** Grain-oriented electrical steel is a key material for transformers.
- **Limits:** Matters for transformers, much less for chargers and power supplies in the same group.
- **Source:** [European Commission, DG Trade (17 January 2022). Commission extends anti-dumping duties on grain-oriented flat rolled products of silicon-electrical steel](https://policy.trade.ec.europa.eu/news/commission-extends-anti-dumping-duties-grain-oriented-flat-rolled-products-silicon-electrical-steel-2022-01-17_cs)
- **Also:** [Commission Implementing Regulation (EU) 2026/2133 of 18 September 2026, provisional safeguard measure on grain-oriented electrical steel](https://eur-lex.europa.eu/eli/reg_impl/2026/2133/oj/eng)

**Transformer steel, narrow** (`722611`) · Strong

- **What the source says:** Grain-oriented electrical steel is a key material for transformers.
- **Limits:** Matters for transformers, much less for chargers and power supplies in the same group.
- **Source:** [European Commission, DG Trade (17 January 2022). Commission extends anti-dumping duties on grain-oriented flat rolled products of silicon-electrical steel](https://policy.trade.ec.europa.eu/news/commission-extends-anti-dumping-duties-grain-oriented-flat-rolled-products-silicon-electrical-steel-2022-01-17_cs)
- **Also:** [Commission Implementing Regulation (EU) 2026/2133 of 18 September 2026, provisional safeguard measure on grain-oriented electrical steel](https://eur-lex.europa.eu/eli/reg_impl/2026/2133/oj/eng)

### Computer chips (HS 8542)

**Pure silicon** (`280461`) · Strong

- **What the source says:** Silicon is the most common material for chip wafers.
- **Limits:** The code also covers silicon for solar cells.
- **Source:** [Baskaran, G. and Schwartz, M. (7 October 2024). From Mine to Microchip. Center for Strategic and International Studies](https://www.csis.org/analysis/mine-microchip)

**Gallium** (`81129289`) · Strong

- **What the source says:** Gallium is used to make GaN and GaAs high-performance chips.
- **Limits:** Special chips only. Most chips are made of silicon.
- **Source:** [Baskaran, G. and Schwartz, M. (7 October 2024). From Mine to Microchip. Center for Strategic and International Studies](https://www.csis.org/analysis/mine-microchip)
- **Also:** [U.S. Geological Survey (2026). Mineral Commodity Summaries 2026. doi:10.3133/mcs2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf)

**Germanium** (`81129295`) · Medium

- **What the source says:** Germanium is used in high-speed transistors.
- **Limits:** Also used in fibre optics and night vision, so only part goes into chips.
- **Source:** [Baskaran, G. and Schwartz, M. (7 October 2024). From Mine to Microchip. Center for Strategic and International Studies](https://www.csis.org/analysis/mine-microchip)
- **Also:** [U.S. Geological Survey (2026). Mineral Commodity Summaries 2026. doi:10.3133/mcs2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf)

### Medicines (HS 3004)

**Penicillins** (`294110`) · Medium

- **What the source says:** Active ingredients such as penicillin are made first and then formulated into finished antibiotics.
- **Limits:** Antibiotics only, not medicines in general. Commissioned by an industry group.
- **Source:** [Roland Berger for Pro Generika (December 2016). Study to assess the supply of (generic) antibiotics in Germany](https://www.rolandberger.com/publications/publication_pdf/roland_berger_20161213_progenerika_antibiotikastudie2016_en.pdf)
- **Also:** [Study of US antibiotic imports 1992-2024, JAMA Health Forum. PMC12495497](https://pmc.ncbi.nlm.nih.gov/articles/PMC12495497/)

**Other antibiotics** (`294190`) · Medium

- **What the source says:** The same steps apply to other antibiotics, with macrolides as an example.
- **Limits:** Mixed code. Commissioned by an industry group.
- **Source:** [Roland Berger for Pro Generika (December 2016). Study to assess the supply of (generic) antibiotics in Germany](https://www.rolandberger.com/publications/publication_pdf/roland_berger_20161213_progenerika_antibiotikastudie2016_en.pdf)
- **Also:** [Study of US antibiotic imports 1992-2024, JAMA Health Forum. PMC12495497](https://pmc.ncbi.nlm.nih.gov/articles/PMC12495497/)

**Tetracyclines** (`294130`) · Medium

- **What the source says:** Doxycycline, a tetracycline, is named among the key antibiotics that depend on imports.
- **Limits:** About the US, not Europe.
- **Source:** [CIDRAP, University of Minnesota. US relies heavily on China, other nations for antibiotics](https://www.cidrap.umn.edu/resilient-drug-supply/us-relies-heavily-china-other-nations-antibiotics)
- **Also:** [Study of US antibiotic imports 1992-2024, JAMA Health Forum. PMC12495497](https://pmc.ncbi.nlm.nih.gov/articles/PMC12495497/)

**Cortisone and similar** (`293721`) · Strong

- **What the source says:** Prednisone is the active substance in many approved medicines in the EU.
- **Limits:** About prednisone. Medicines are a very broad group, and the largest sellers may not make these.
- **Source:** [European Medicines Agency (15 October 2025). Prednisone: list of nationally authorised medicinal products, PSUSA/00002510/202501](https://www.ema.europa.eu/en/documents/psusa/prednisone-list-nationally-authorised-medicinal-products-psusa-00002510-202501_en.pdf)

### Filters and catalysts (HS 8421)

**Palladium** (`711021`) · Medium

- **What the source says:** About 81% of palladium demand in 2025 went into vehicle catalysts, and about 84% in Europe.
- **Limits:** Industry source. The product group also contains ordinary filters without palladium.
- **Source:** [International Platinum Group Metals Association (May 2026). Palladium factsheet](https://ipa-news.com/assets/pdfs/factsheets/2026-05-ipa-palladium-factsheet.pdf)

**Rhodium** (`711031`) · Medium

- **What the source says:** About 84% of rhodium demand in 2025 went into vehicle catalysts.
- **Limits:** Industry source. The product group also contains ordinary filters without rhodium.
- **Source:** [International Platinum Group Metals Association (May 2026). Rhodium factsheet](https://ipa-news.com/assets/pdfs/factsheets/2026-05-ipa-rhodium-factsheet.pdf)

### Turbines (HS 8411)

**Cobalt** (`810520`) · Strong

- **What the source says:** Superalloys in turbine blades contain cobalt.
- **Limits:** About jet engine blades. The code also covers cobalt for other uses.
- **Source:** [U.S. Geological Survey. Mineral supply chain risk methodology: jet engine turbine blades (illustration)](https://www.usgs.gov/media/images/mineral-supply-chain-risk-methodology)

**Rare earth compounds** (`284690`) · Medium

- **What the source says:** Yttrium is a key part of the heat-protective coating on turbine blades, in jet engines and power turbines.
- **Limits:** The code covers all rare earth compounds, not only yttrium. Magazine article.
- **Source:** [IEEE Spectrum. Article on the rare earth shortage](https://spectrum.ieee.org/rare-earth-shortage)
- **Also:** [U.S. Geological Survey (2025). Mineral Commodity Summaries 2025, Yttrium](https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-yttrium.pdf)

**Jet engine parts** (`841191`) · Strong

- **What the source says:** The official product name says these are parts of jet engines.
- **Limits:** The product group also contains parts for power turbines. Engine parts are often sent back and forth for repair.
- **Source:** [Commission Implementing Regulation (EU) 2024/2522, Combined Nomenclature 2025 (official product definitions)](https://eur-lex.europa.eu/eli/reg_impl/2024/2522/oj/eng)

### Refrigeration and heat pumps (HS 8418)

**Metal magnets** (`850511`) · Strong

- **What the source says:** Heat pumps depend on permanent magnets, and there are few quick alternatives if imports from China stop.
- **Limits:** Heat pumps, not ordinary fridges and freezers.
- **Source:** [Carrara, S. et al. (2023). Supply chain analysis and material demand forecast in strategic technologies and sectors in the EU: a foresight study. European Commission, Joint Research Centre, JRC132889. doi:10.2760/386650](https://single-market-economy.ec.europa.eu/document/download/a5a7b598-6542-42c3-9b32-ba98b6a959f8_en)

**Printed circuits** (`853400`) · Strong

- **What the source says:** Inverters, pumps and fans in heat pumps all need printed circuit boards and chips.
- **Limits:** Heat pumps, not ordinary fridges and freezers. Almost all electronics contain circuit boards.
- **Source:** [Carrara, S. et al. (2023). Supply chain analysis and material demand forecast in strategic technologies and sectors in the EU: a foresight study. European Commission, Joint Research Centre, JRC132889. doi:10.2760/386650](https://single-market-economy.ec.europa.eu/document/download/a5a7b598-6542-42c3-9b32-ba98b6a959f8_en)

**Refrigerant HFO** (`290351`) · Weak, not used in the ranking

- **What the source says:** Heat pumps can use fluorinated gases, and China dominates that supply.
- **Limits:** The report does not name this specific refrigerant, and others are common.
- **Source:** [Carrara, S. et al. (2023). Supply chain analysis and material demand forecast in strategic technologies and sectors in the EU: a foresight study. European Commission, Joint Research Centre, JRC132889. doi:10.2760/386650](https://single-market-economy.ec.europa.eu/document/download/a5a7b598-6542-42c3-9b32-ba98b6a959f8_en)

**Compressors for cooling** (`841430`) · Strong

- **What the source says:** The official product name says these are compressors used in refrigerating equipment.
- **Limits:** Large EU makers of cooling equipment may build their own compressors, which trade data does not show.
- **Source:** [Commission Implementing Regulation (EU) 2024/2522, Combined Nomenclature 2025 (official product definitions)](https://eur-lex.europa.eu/eli/reg_impl/2024/2522/oj/eng)
- **Also:** [Carrara, S. et al. (2023). Supply chain analysis and material demand forecast in strategic technologies and sectors in the EU: a foresight study. European Commission, Joint Research Centre, JRC132889. doi:10.2760/386650](https://single-market-economy.ec.europa.eu/document/download/a5a7b598-6542-42c3-9b32-ba98b6a959f8_en)

### Pumps (HS 8413)

**Metal magnets** (`850511`) · Strong

- **What the source says:** The permanent magnet in the motor is a key component of circulation pumps, and the study discusses neodymium.
- **Limits:** Circulation pumps for heating and cooling. Most other pumps have no magnets.
- **Source:** [Viegand Maagøe for the European Commission, DG Energy (April 2018). Review study on Circulators, final report](https://www.energimyndigheten.se/globalassets/energieffektivisering_/jag-ar-saljare-eller-tillverkare/dokument/produkter-med-krav/cirkulationspumpar/review-study-circulators---final-report---vm-april-2018.pdf)

### Compressors and fans (HS 8414)

**Metal magnets** (`850511`) · Weak, not used in the ranking

- **What the source says:** Cooling fans appear among the products affected by rare earth shortages.
- **Limits:** Only a label in a chart. The largest product here is a turbo compressor.
- **Source:** [International Energy Agency (2026). Rare Earth Elements: Pathways to secure and diversified supply chains. Revised version, May 2026](https://iea.blob.core.windows.net/assets/88d2b060-4c5b-46cc-8727-c60576cb937d/RareearthelementsPathwaystosecureanddiversifiedsupplychains.pdf)

### Computers (HS 8471)

**Printed circuits** (`853400`) · Strong

- **What the source says:** Circuit boards are listed as components of servers, tablets and laptops, and as a component with high supply risk.
- **Limits:** Almost all electronics contain circuit boards. China's share of world production is lower than its share of EU supply.
- **Source:** [Carrara, S. et al. (2023). Supply chain analysis and material demand forecast in strategic technologies and sectors in the EU: a foresight study. European Commission, Joint Research Centre, JRC132889. doi:10.2760/386650](https://single-market-economy.ec.europa.eu/document/download/a5a7b598-6542-42c3-9b32-ba98b6a959f8_en)

**Rectifiers** (`85044083`) · Medium

- **What the source says:** A server's power supply unit turns alternating current into direct current, which is what a rectifier does.
- **Limits:** About servers. The product code only says rectifiers, not that they are for computers.
- **Source:** [Commission Regulation (EU) 2019/424, ecodesign requirements for servers and data storage products](https://eur-lex.europa.eu/eli/reg/2019/424)

### Phones and network equipment (HS 8517)

**Printed circuits** (`853400`) · Strong

- **What the source says:** Circuit boards are listed as components of smartphones, and as a component with high supply risk.
- **Limits:** Almost all electronics contain circuit boards.
- **Source:** [Carrara, S. et al. (2023). Supply chain analysis and material demand forecast in strategic technologies and sectors in the EU: a foresight study. European Commission, Joint Research Centre, JRC132889. doi:10.2760/386650](https://single-market-economy.ec.europa.eu/document/download/a5a7b598-6542-42c3-9b32-ba98b6a959f8_en)

**Phone parts** (`851779`) · Strong

- **What the source says:** The official product name says these are parts of phones and other communication equipment.
- **Limits:** A broad code that covers many kinds of parts.
- **Source:** [Commission Implementing Regulation (EU) 2024/2522, Combined Nomenclature 2025 (official product definitions)](https://eur-lex.europa.eu/eli/reg_impl/2024/2522/oj/eng)
- **Also:** [Carrara, S. et al. (2023). Supply chain analysis and material demand forecast in strategic technologies and sectors in the EU: a foresight study. European Commission, Joint Research Centre, JRC132889. doi:10.2760/386650](https://single-market-economy.ec.europa.eu/document/download/a5a7b598-6542-42c3-9b32-ba98b6a959f8_en)

### Gears and shafts (HS 8483)

**Forged bars, alloy steel** (`722840`) · Medium

- **What the source says:** Forged round bars are used for gears, among other things.
- **Limits:** Manufacturer's own page. Forged bars have many other uses, and gears can also be made from rolled steel.
- **Source:** [Scot Forge. Forged round bars (manufacturer's product page)](https://www.scotforge.com/forged-products/bars/forged-round-bar)

**Forged bars, other steel** (`721410`) · Medium

- **What the source says:** Forged round bars are used for gears, among other things.
- **Limits:** Manufacturer's own page. Forged bars have many other uses, and gears can also be made from rolled steel.
- **Source:** [Scot Forge. Forged round bars (manufacturer's product page)](https://www.scotforge.com/forged-products/bars/forged-round-bar)

### Stainless steel (HS 7219)

**Manganese metal** (`811100`) · Medium

- **What the source says:** Manganese flake, a form of manganese metal, has mainly been used in stainless steel and aluminium.
- **Limits:** Market press. Steelmakers can also use ferromanganese, which is a different product.
- **Source:** [Fastmarkets. Long road ahead for 'green' manganese metal](https://fastmarkets.com/?p=36789)

### Aluminium sheets (HS 7606)

**Magnesium, pure** (`810411`) · Strong

- **What the source says:** The main use of magnesium metal is as an addition to aluminium.
- **Limits:** Based on the US. In 2025, most new magnesium there went into castings for cars.
- **Source:** [U.S. Geological Survey. Magnesium statistics and information](https://www.usgs.gov/index.php/centers/national-minerals-information-center/magnesium-statistics-and-information)
- **Also:** [U.S. Geological Survey (2026). Mineral Commodity Summaries 2026, Magnesium Metal](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-magnesium-metal.pdf)

**Magnesium, alloyed** (`810419`) · Strong

- **What the source says:** The main use of magnesium metal is as an addition to aluminium.
- **Limits:** Based on the US. In 2025, most new magnesium there went into castings for cars.
- **Source:** [U.S. Geological Survey. Magnesium statistics and information](https://www.usgs.gov/index.php/centers/national-minerals-information-center/magnesium-statistics-and-information)
- **Also:** [U.S. Geological Survey (2026). Mineral Commodity Summaries 2026, Magnesium Metal](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-magnesium-metal.pdf)

## Considered and left out

| Product group | Reason |
|---|---|
| Tungsten bars in cutting tools | Suggested by AIPNET, but wrong. Cutting tools use tungsten carbide, while bars are used for things like welding electrodes |
| Jet engines in aircraft parts | Suggested by AIPNET, but the code for aircraft parts does not include engines |
| Chloramphenicol in medicines | An older antibiotic. I could not confirm that it is important in the EU |
| Tyre valves, flight data recorders | The match was wrong, or the code mixes too many products |
| About 20 other chemicals | AIPNET matched almost all of them with medicines, which says little about how they are used |
| Control systems (8537) | Contain chips and circuit boards, like almost all electronics, so the link says little |
| Medical instruments (9018) | No well-documented critical input found |
| Switches and connectors (8536) | No well-documented critical input found |
| Enriched uranium (2844) | Handled separately. According to the Euratom Supply Agency, Russia's share of the EU's enrichment was 22.6% in 2025 ([S&P Global](https://www.spglobal.com/energy/en/news-research/latest-news/electric-power/062626-eu-enriched-uranium-imports-from-russia-rise-as-region-seeks-to-curb-dependence)) |

## Data sources

| Data | Used for |
|---|---|
| [Eurostat Comext, DS-045409](https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data/DS-045409) | EU countries' trade in the inputs |
| Statistics Sweden (SCB), tables TAB1650, TAB1663 and TAB6084 in the [Statistical Database](https://www.statistikdatabasen.scb.se) | Swedish imports and production |
| GeoDep (CEPII) | How concentrated world exports are |
| [UN Comtrade](https://comtradeplus.un.org) | World exports, used to see if other countries could replace China |
| National Board of Trade Sweden (June 2026), [Strategic Dependencies in Swedish Imports](https://www.kommerskollegium.se/en/analyses-and-seminars/published/report/2026/strategic-dependencies-in-swedish-imports/) | Method and strategic products |

### Input links for all products: AIPNET

Fetzer, T., Lambert, P. J., Feld, B. and Garg, P. (2024). *AI-Generated Production Networks: Measurement and Applications to Global Trade*. CESifo Working Paper 11497. [Paper](https://www.ifo.de/DocDL/cesifo1_wp11497.pdf) · [Data](https://aipnet.io/data/), data pack of 4 December 2024, HS 2022 at 6 digits.

- **What it is:** 450,674 pairs of products, where one could be an input to the other.
- **How I use it:** to search for candidates. The links show what is technically possible, not what is actually used. My conclusions rest only on links with their own source.
- **Access:** the file is not included in this repository. Request it from aipnet.io and save it in `data/reference/aipnet/`.

## Related research

- Baldwin, R., Freeman, R. and Theodorakopoulos, A. (2023). [Hidden Exposure: Measuring US Supply Chain Reliance](https://www.brookings.edu/articles/hidden-exposure-measuring-us-supply-chain-reliance/). Brookings Papers on Economic Activity. Follows inputs inside inputs, by industry.
- Ali-Yrkkö, J. and Bøegh Nielsen, P. (2026). [Hidden Networks: Value Chain Vulnerability and Indirect Sourcing in the Nordic Region](https://www.etla.fi/wp-content/uploads/ETLA-Raportit-Reports-181.pdf). Etla Report 181. Indirect imports from Nordic suppliers, Sweden included.
- Banin, M., D'Agostino, M., Gunnella, V. and Lebastard, L. (2025). [How vulnerable is the euro area to restrictions on Chinese rare earth exports?](https://www.ecb.europa.eu/press/economic-bulletin/focus/2025/html/ecb.ebbox202506_01~44d432008e.en.html) ECB Economic Bulletin 6/2025.
- Sveriges Riksbank (2025). [Imports from China and effects of changes in trade patterns](https://www.riksbank.se/globalassets/media/rapporter/ekonomiska-kommentarer/engelska/2025/imports-from-china-and-effects-of-changes-in-trade-patterns.pdf). Economic Commentary. Chinese content in Swedish imports, including via Germany.
- Baur, A. and Flach, L. (2022). [German-Chinese Trade Relations: How Dependent is the German Economy on China?](https://www.cesifo.org/DocDL/EconPol-PolicyReport_38_0.pdf) EconPol Policy Report 38.
