# atex-two-prices

This backs my Seeking Alpha piece on Anterix (ATEX), December 2026. The question is what has happened since April and what each event is worth. From the FCC's 10 MHz order (18 Feb 2026) to 30 April the stock averaged $39.54. I calibrate the model to that price (it takes utility signings growing about 8% a year), then value each event since, one at a time: the Lynk satellite test license, Grain's resale to SpaceX at $1.72, the 3GPP draft 5 MHz channel, OMB's approval of the 10 MHz form, the county clearing record, the Bloomberg report, and the lack of new utility agreements. Together they're worth about $11.50 a share, taking fair value to $51 (range $27-65; 12-month target $56). The stock was $115.06 on 4 Dec. since_april.py does all of this.

atex_valuation_model.xlsx is the same valuation as a spreadsheet. Change the blue inputs and the odds table, grid and what-changes table update. It matches valuation.py and what_changes.py. Both now use the same 2,905m inventory in every case and charge tax on every case: the no deal and access cases at 21% after NOLs, and the sale case on the gain over an estimated $212m tax basis with federal NOLs offsetting up to 80% of it.

Everything runs on plain Python 3, no packages (the 3GPP part of tracker.py and band106_channels.py use openpyxl or the standard zipfile module). From any folder:

    python scripts/two_prices.py

Then the same for the others. Each one prints its numbers; my run on 5 Dec 2026 is in results/.

## Scripts

two_prices.py prints the T-Mobile to Grain price, the Grain to SpaceX price and both per MHz-POP.

implied_price.py prints Anterix's market cap, enterprise value, EV per MHz-POP and the value added from 25 Nov to 4 Dec.

utility_pace.py prints contract value signed since Dec 2020, the yearly pace against cash spend, the no deal value and the runway (cash plus contracted cash against opex plus clearing).

deal_value.py prints the per share value of a satellite sale, the odds $115.06 needs, the value at T-Mobile's price and the sale price that justifies $115.06.

insiders.py prints 2026 open market sales and purchases from Form 4s, how much was outside 10b5-1 plans, and the buyback history. The post's insider figures ($34.9m sold, $32.9m outside plans, Guttman-McCabe's $19.7m on 15 June and 25 August) come from here, with every Form 4 link in data/form4_2026.csv.

scs_supply.py prints how much spectrum FCC 26-71 would add for direct to device.

broadband_map.py prints how many counties and people have a 900 MHz broadband license, how many are sold or leased to utilities, how many Anterix holds free of a utility, whether any 10 MHz licenses exist, the ten largest counties, and the pace of new licenses.

channel_map.py prints, county by county, how much of the 935-940 MHz downlink third parties still use (from FCC site-based licenses), the ten biggest counties, and how long clean 10 MHz takes at the observed pace. build_site_extract_from_uls.py rebuilds its input from the raw FCC files (l_LMcomm.zip and l_LMpriv.zip, about 500 MB).

options_implied.py fits a volatility smile to ATEX option prices (4 Dec 2026 close) and prints the risk-neutral probability of the stock finishing above each price.

access_comp.py prices satellite access from AST SpaceMobile's Ligado deal, per MHz-POP.

model.py builds the no deal value (contracted cash, the utility sell-down over the 2,905m inventory, taxed at 21% after the $194.2m federal NOL) and the access case (also taxed). valuation.py is the valuation in the post: the anchor before and after tax, the sale case before and after tax, the central fair value ($40 at 20/20/60), the 15-30% sale-odds values, the access-weight sensitivity, the after-tax grid and range ($31-57), the before-tax range ($32-65), the sale odds built from three steps (12% / 20% / 32%), the odds $115.06 needs by sale price and years to cash, after tax with the before-tax figure, and how little those odds move as the no deal value changes.

post_order_price.py prints what the stock did after the FCC created the 10 MHz license on 18 Feb 2026: $34.44 to $48.32 over the ten weeks to 30 April, the climb through May, the 26% jump on the 11 June results call, and the range before and after the Bloomberg story. data/atex_closes_2026.csv is every 2026 close from Yahoo Finance's chart API, checked against Seeking Alpha's price history.

options_modelfree.py is the options check the post relies on. No fitted curve: the chance of finishing above $150 comes straight from call spreads at listed strikes, with bid-ask bounds, and the average price below $150 from the $150 put. At mid prices it's 21% to 25% above $150 and an average of $74 to $88 below; across the bid-ask the chance runs from about 3% to 47%. That's why the post calls the options a soft check.

price_target.py is the 12-month target: the probability-weighted value in December 2027 across four states (sale signed, access signed, nothing signed with 10 MHz issued, nothing signed with 10 MHz stuck). $46 after tax, $50 before. It also prints the Hold rule (Hold at $57, the top of the after-tax range) and the payoff from $115.06: -60% probability-weighted, -72% in the worst state, +30% after tax and +59% before on a Grain-priced sale.

since_april.py is the valuation in the post. It sets an April state and a December state (chance 10 MHz becomes usable, when 10 MHz utility deals start, utility signing growth, the three sale steps, the sale price, the access weight), calibrates utility growth so April fair value equals the market's average price from the order to 30 April, values each event since then in order, and prints the fair value, the range, the 12-month target (fair value rolled forward a year at 10%), the rating rule (Sell more than 25% above target, Hold within 25%, Buy more than 25% below), the two-way table of utility growth against sale odds, the dated what-changes table and the cost-of-equity check. valuation.py and price_target.py are the earlier versions, kept for reference; they treat 10 MHz as certain.

county_readiness.py writes results/county_readiness.csv: every county's 900 MHz status (Anterix 3x3 with no utility, utility 3x3, no third-party station on the downlink on file, third parties under 0.5 MHz, third parties 0.5 MHz or more) and its distance to Class I mainline. It checks management's "40% of counties cleared for 10 MHz": 89% of counties are licensed or have no third-party downlink station on file, which is an upper bound, so the claim fits FCC records by county count. By people it's 56%, and 63 of the 100 most populous counties still have third-party stations. The map in the post is drawn from this file.

options_oi.py prints call open interest by expiry from Nasdaq's 4 Dec 2026 chain. At $120-135 it's about 175k shares, 0.9% of shares outstanding, too small to have driven the late-November move.

fy26_income.py shows where FY26's $90.6m net income came from: $6.5m of revenue against $52.7m of operating costs, a $105.4m non-cash gain on exchanging narrowband for broadband licenses and a $34.8m gain on license sales. From 1 January 2026 new spectrum sales are booked as revenue and cost of sales rather than as a gain.

calculator.html is the "set your own odds" calculator: open it in a browser, move the three sale-odds steps, the sale price, years to cash, the chance 10 MHz becomes usable, tax, access weight and no-deal value, and it shows fair value and the odds the share price needs. Same formulas as valuation.py.

rate_sensitivity.py reruns the valuation at a 12% and 15% cost of equity: fair value $37 and $34, ranges $29-54 and $26-49.

floor_implied.py is the earlier version of the options cross-check, with a fitted curve. It turns the 4 Dec 2026 option prices into a risk-neutral distribution for May and December 2027, prints the chance of finishing above $150 and the average price below and above it, and compares that with my value of the no-sale outcomes and with what $115.06 implies for them. Risk-neutral, wide spreads, a quadratic smile: a cross-check, not a measurement.

deal_value.py is my first pass (untaxed, 3,000m MHz-POPs, two years to cash). It's kept for reference and valuation.py replaces it.

base_rates.py prints what happened to the spectrum holders publicly linked to satellite buyers in 2025-26 (data/base_rates.csv, with sources). Anterix is listed but left out of the count. The post uses these as precedents, not as a probability. Six cases and my own categories don't make a statistic.

what_changes.py prints the fair value after each dated event, including 3GPP adding a 5 MHz channel to band 106, I wrote down before it happens (effective-date notice, delay past March 2027, FCC ruling out satellite build-out, 5x5 applications in big counties, an AAR agreement, a first top-ten 5x5 grant, SpaceX and Anterix together in the docket, a signed sale).

fair_value_mark.py divides the 10-K's booked value of new broadband licenses (FY25, FY26) by the MHz-POPs of the counties the FCC shows first licensed in those years. The county counts tie out exactly (67 and 219).

inventory_rebuild.py rebuilds management's ~3bn MHz-POPs from FCC and Census data and splits it by clearing difficulty, with a railroad-ribbon sensitivity.

clearing_activity.py prints three separate series a year: new broadband counties (each county counted once, in the year of its first active broadband license, with people covered), third-party cancellations on 935-940 MHz site licenses, and assignments of those licenses into Anterix. Modifications are printed in brackets but left out, because a modification can be a retune or a routine change. The county total ties to broadband_map.py (431 counties, 55.9m people).

railroad_footprint.py measures the distance from each county's census internal point to the nearest Class I mainline and prints the share of people and of Anterix's inventory within 70 miles (half the FCC's 140-mile swath), with 35, 50 and 100 mile sensitivities, and the inventory if the swath stays at 6 MHz.

rally_fade.py prints where the stock was 30 and 90 days after each earlier deal headline, against the close before and the one-week peak.

spacex_side.py prints SpaceX's two recorded spectrum prices per MHz-POP and what Anterix's inventory would cost against Starlink revenue.

nextnav_compare.py prints NextNav's and Anterix's enterprise value per MHz-POP on the same basis.

options_term.py prints at-the-money implied vol by expiry and the forward vol between expiries.

clearing_cost.py prints clearing and license spend per MHz-POP licensed, FY22-FY26, from SEC XBRL cash flow data and the FCC license file, and contract value signed by year.

spacex_capacity.py does the path-loss and downlink arithmetic and scores SpaceX's low-band alternatives (data/spacex_options.csv).

holders.py prints the 13D/13G holders and the short interest history.

option_trades.py prices the generic option structures in the post at mid.

data/management_scorecard.csv lists management's quantitative statements since 2024 and what happened.

results/estimates_table.csv and results/catalysts.csv are the estimates table and the dated catalyst list.

deal_prices.py prints what each utility paid per MHz-POP using the counties the FCC shows it holding.

chart_data.py writes the CSVs behind the charts.

band106_channels.py reads the 3GPP specifications and prints the channel bandwidths defined for band 106: 1.4 and 3 MHz in LTE (TS 36.101 V20.1.0) and 3 MHz in NR (TS 38.101-1 V20.1.0), no 5 MHz. The specs aren't in the repo; the script says where to download them.

data/record_checks_2026-12-05.csv lists the record checks behind the post with their sources: the railroads' license history (the 2026 renewal is their normal ten-year cycle; the 2025 modification was AAR certifying its five-year move out of the middle block), T-Mobile's 10-Q on the Grain price, SpaceX's October FCC meetings, Anterix and AAR filings in WT 24-99, insider sales since 25 November, Anterix's strategic review, the 3GPP channel sizes, and one utility rate case I read and didn't use.

data/3gpp_ran4_band106_tdocs.csv lists every RAN4 contribution on band 106 from meetings #118 to #121 (2026), from the public tdoc lists, including the endorsed draft change adding a 5 MHz channel to n106.

tracker.py is the weekly check. It lists new filings in the three FCC dockets (flagging Anterix, the railroads and SpaceX), any Federal Register notice on the band, Anterix's SEC filings, and the status of every band 106 document in the latest 3GPP lists. With --uls it also counts 6 MHz and 10 MHz broadband licenses in the FCC's weekly file. My first run is in results/tracker_2026-12-05.txt.

UPDATES.md has the follow-ups I wrote before the March 2027 3GPP plenary, and the log of every update I post. SOURCES.md lists every primary document behind the post.

## Data

data/inputs.csv has every single input with the document it came from. data/contracts.csv has the 11 utility agreements. data/form4_2026.csv has every Form 4 transaction filed in 2026 with the filing URL, and the 10b5-1 box as ticked on the form. data/atex_closes_jun_dec_2026.csv is daily closes. data/fcc_uls_900mhz_broadband_licenses.csv is every 900 MHz broadband license and lease in the FCC file, with county, licensee, grant date and frequencies. data/census_county_pop_2020.csv is the census base population for every county. data/class1_mainline_points.csv is the Class I mainline network as points (DOT, net = M). data/census_gazetteer_counties_2020.txt is the Census county gazetteer with internal points. data/handsets.csv is Apple's band lists for the iPhone 18 Pro and Pro Max, i.e. which of them support band 26/n26 (the 800 MHz block SpaceX is buying) and band 106/n106 (Anterix).

## Sources

DOT Class I rail network https://geo.dot.gov/server/rest/services/hosted/North_American_Class_1_Rail/FeatureServer/0
OMB history for the FCC's Form 601 collection, control number 3060-0798 (ICR 202609-3060-012 approved 11/02/2026; the 3x3 precedent ICR 202010-3060-002 approved 12/10/2020), search at https://www.reginfo.gov/public/do/PRAOMBHistory

FCC public notice DA 26-1218 (SpaceX-Grain applications) https://docs.fcc.gov/public/attachments/DA-26-1218A1.pdf
AAR comments, WT Docket 24-99, 24 Nov 2026 https://www.fcc.gov/ecfs/document/26110085152/1

AST SpaceMobile 10-Q Q3 2026 https://www.sec.gov/Archives/edgar/data/1780312/000119312526453759/asts-20260930.htm
FCC order approving T-Mobile to Grain, DA 26-653 https://docs.fcc.gov/public/attachments/DA-26-653A1.txt
FCC small entity compliance guide for the 900 MHz order, DA 26-1175 https://docs.fcc.gov/public/attachments/DA-26-1175A1.pdf
SpaceX letter of 10 Aug 2026 in WT Docket 24-99 https://www.fcc.gov/ecfs/document/26110070253/1
ATEX option chain (Nasdaq), saved in data/atex_options_close_2026-12-04.csv

FCC ULS bulk downloads https://data.fcc.gov/download/pub/uls/complete/ (l_market.zip for licenses, a_market.zip for applications)
Census county population totals https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv
FCC 5x5 900 MHz Report and Order, Federal Register version https://public-inspection.federalregister.gov/2026-06239.pdf

Anterix 10-Q Q2 FY27 https://www.sec.gov/Archives/edgar/data/1304492/000130449226000057/atex-20260930.htm
Anterix Q2 FY27 press release https://www.sec.gov/Archives/edgar/data/1304492/000130449226000056/atex-09302026xpressrelease.htm
Anterix 10-K FY26 https://www.sec.gov/Archives/edgar/data/1304492/000130449226000027/atex-20260331.htm
Anterix buyback 8-K https://www.sec.gov/Archives/edgar/data/1304492/000130449226000053/atex-20260916.htm
T-Mobile 10-Q Q3 2026 https://www.sec.gov/Archives/edgar/data/1283699/000128369926000129/tmus-20260930.htm
SpaceX 10-Q Q3 2026 https://www.sec.gov/Archives/edgar/data/1181412/000162828026066880/spcx-20260930.htm
NextNav 10-Q Q3 2026 https://www.sec.gov/Archives/edgar/data/1865631/000155485526002348/nn-20260930.htm
FCC 26-71 https://docs.fcc.gov/public/attachments/FCC-26-71A1.pdf
Census 2020 apportionment https://www2.census.gov/programs-surveys/decennial/2020/data/apportionment/apportionment-2020-table02.pdf
Apple iPhone 18 Pro specs https://www.apple.com/iphone-18-pro/specs/
Anterix on the iPhone 18 Pro and Duo https://investors.anterix.com/news-releases/news-release-details/new-iphone-models-are-first-apple-devices-operate-dedicated
Anterix Q1 FY27 call transcript https://investors.anterix.com/static-files/3a5afacf-827a-414c-980e-697aae986a02
RCR Wireless on the Grain to SpaceX deal https://rcrwireless.com/20261009/network-infrastructure/spacex-grabs-earthquake-800-mhz-deal-as-starlink-rocks-us-telcos

## Things to be careful with

The book-value mark is rule-based (lower of 600 MHz auction pricing or contract price), so it's a floor-ish accounting number, not a market price.

Modifications in the license-history file aren't all retunes, and clearing agreements can exist before anything is filed, so clearing_activity.py is an indicator, not a full count.

The railroad footprint is a proxy. The ribbon license in ULS (WPSF894) has no map, so I use all Class I mainline and a county's internal point. If the ribbon follows fewer lines, the share is lower. The 5x5 rules let an applicant show how it will protect an incumbent, but the ribbon license lists no fixed sites (only area-of-operation records), so the spacing test doesn't fit it. The idea of protecting it in a 5 MHz carrier's guard band also assumes a 5 MHz channel the 3GPP standard doesn't define yet for band 106. In 2020 Anterix and AAR did agree a move (FCC 20-67), and AAR took the five years it had asked for. AAR's cost figures ($41m + $69m) are for its ongoing relocation, per the order's summary of the record, and may not be the price of a 5x5 deal. inventory_rebuild.py's 30/50/70% sensitivity is kept for reference.

The OMB-to-license lags (71 and 237 days) come from one precedent, the 3x3 rollout in 2020-21.

The rally check has four earlier events and the last one is too recent for 90 days.

Option probabilities are risk-neutral and some strikes have wide spreads. I read them as a distribution for context, not as the market's odds of a deal.

The site-based map only counts stations whose FCC location record has a county (about 94% of them), and it ignores the 70-mile protection zone and other parties' geographic licenses, so it understates the clearing job.

The access price comes from one deal, AST-Ligado, which was mid-band spectrum sold out of bankruptcy. I scale it by SpaceX's own low/mid band ratio; that adjustment is my judgement.

The scenario odds (20/20/60, with sale odds as a 15-30% range) are mine. The sale odds are built from three steps in valuation.py so each can be argued with. base_rates.py shows the precedents I looked at; six holders is a small sample, and 'linked to a satellite buyer' is my definition (named in a SpaceX filing, a press report of interest, or an analyst's named pick). The odds moves in what_changes.py are my judgement too.

The tax basis is an estimate: license book value less the deferred tax liability grossed up at 21%. Section 382 could limit the NOLs further, and state tax is ignored. A company sale avoids the tax on a license sale, but the buyer inherits the low basis, so the true value sits between the pre-tax and after-tax numbers.

The FCC file is a snapshot. Licenses get granted every week, so rerun it with the latest l_market.zip before trusting the counts.

Licensed is not the same as cleared. Management says 40% of counties are cleared for 10 MHz. The FCC file only shows licenses.

Call signs starting with L are spectrum leases. I treat a county with an Anterix license plus an L record as leased to that utility.

Per-deal prices use 6 MHz and the counties delivered so far. SDG&E and LCRA still have counties to come, NorthWestern is left out because most of it isn't delivered.

The $8bn Grain to SpaceX price is reported, not filed. SpaceX's Q3 10-Q doesn't mention the deal.

14 MHz is 817-824 paired with 862-869 MHz per FCC 26-71 para 21. T-Mobile's $0.78 is its base price only. It also keeps 50% of Grain's upside above a return, so its all-in price is higher than $0.78 once SpaceX closes.

The Treasury payment is an upper bound (28% of the band at the $0.93 auction average). The company says its average has been lower. Older scripts (deal_value.py, implied_price.py) are from earlier drafts and use management's 3,000m inventory; the post's numbers come from valuation.py and what_changes.py.

$250m of clearing is my number. Management won't give one. deal_value.py shows $0 and $500m too.

Prices are closes as of 4 Dec 2026.

## Corrections

6 Dec 2026. model.py used to print an earlier five-state tree (a $49 fair value, a $56 twelve-month target and an untaxed sale at $1.72) every time valuation.py imported it, so results/valuation.txt carried numbers that didn't match the post. The tree is gone, model.py only builds the no deal and access cases, and results/ is rerun. The post's 15% growth case for the no deal value is $53, not $55 as an earlier draft said.

6 Dec 2026, evening. The valuation moved to since_april.py. The earlier model gave Anterix about $20 in April, when the stock traded at about $40, so I now calibrate to the market's April price and value the news since. It also stops treating 10 MHz as certain (75% now). Fair value $51 (was $40), target $56 (was $46, and no longer from tuned scenario odds), Hold rule now 25% either side of the target.

6 Dec 2026. The management scorecard earlier marked the "40% of counties cleared" claim as "can't verify" against 3x3 licenses in 13.7% of counties. That compared two different things. county_readiness.py does the right comparison and the claim fits FCC records by county count; the row is corrected. results/catalysts.csv also called the call open interest "heavy"; options_oi.py shows it's small, and the line is corrected.

6 Dec 2026, later the same day. I cut the access weight to 20% from 35%. SpaceX has bought spectrum both times (EchoStar, Grain), and the only access deal, AST SpaceMobile's with Ligado, came from a seller in Chapter 11. Fair value moved to $40 from $43, the range to $31-57 from $34-60, the 12-month target to $46 from $48, and the what-changes table down by about $3 a row. The spreadsheet is updated to match.
