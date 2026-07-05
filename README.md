# CodeAlpha_UnemploymentAnalysis

Data Science Internship – Task 2 | CodeAlpha

## Objective
Analyze unemployment rate data across Indian states, understand the impact of Covid-19, and identify patterns that could inform economic or social policy decisions.

## Datasets
- **Unemployment in India.csv** – May 2019 to June 2020, state-level, split by Rural/Urban area.
- **Unemployment_Rate_upto_11_2020.csv** – Jan 2020 to Oct 2020, state-level, with zone (South/North/East/West/Northeast) and geographic coordinates.

Source: [codealpha.tech](https://www.codealpha.tech)

## Project Structure
```
main.py               - runs the full analysis pipeline
data_loader.py          - loads and cleans both datasets
eda.py                    - overall trend, rural vs urban, top states by unemployment
covid_analysis.py           - pre-Covid vs during-Covid comparison, peak month
regional_analysis.py          - zone-wise unemployment comparison
insights.py                     - key findings and policy recommendations
outputs/                          - all generated charts (PNG)
```

## How to Run
```bash
pip install pandas matplotlib seaborn
python main.py
```

## Key Findings
- **Covid-19 impact:** Average unemployment rate rose from **9.51%** (pre-Covid) to **17.77%** (during Covid) — an 87% relative increase.
- **Peak month:** **May 2020**, with unemployment hitting **24.88%**, aligning with India's strictest lockdown period.
- **Worst-affected state:** Tripura had the highest average unemployment rate (28.35%) over the study period.
- **Zone comparison:** The **North zone** had the highest average unemployment rate (15.89%) among all zones in 2020.

## Policy Recommendations
- Target emergency employment programs (e.g. MGNREGA-style schemes) at consistently high-unemployment states/zones.
- Build an automatic rapid-response safety net for future lockdown-like disruptions.
- Focus support on urban informal-sector workers, since urban unemployment spiked sharper than rural during Covid.
- Track monthly unemployment data closely to catch early warning signs of economic shocks.

## Tech Stack
Python, Pandas, Matplotlib, Seaborn

## Internship
Completed as part of the **CodeAlpha Data Science Internship** (July 2026).