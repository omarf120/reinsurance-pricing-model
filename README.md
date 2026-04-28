# Reinsurance Pricing Simulation Project

A Python-based actuarial modeling project designed to simulate insurance losses and evaluate the impact of various reinsurance treaty structures.

This project applies stochastic modeling techniques commonly used in Property & Casualty insurance and reinsurance pricing, including claim frequency-severity simulation, aggregate loss modeling, and treaty-level loss transfer analysis.

---

## Overview

The model simulates annual insurance losses using:

- **Poisson distributions** for claim frequency
- **Lognormal distributions** for claim severity
- **Lognormal distributions** for policy limits

It then applies multiple reinsurance treaty structures to estimate ceded losses, retained losses, and treaty performance.

This project was built to demonstrate practical actuarial and reinsurance pricing concepts using Python.

---

## Current Features

### Claim Simulation Engine
Simulates:

- Individual claim severities by year
- Policy limits by year
- Aggregate annual losses

---

### Reinsurance Treaty Modeling

Currently implemented treaty structures:

#### Excess of Loss (Aggregate XoL)
Protects against annual aggregate losses exceeding an attachment point.

Example:

`$10M xs $5M annual aggregate`

---

#### Excess of Loss Per Risk
Applies an excess layer to each individual claim separately.

Example:

`$500k xs $250k per risk`

---

#### Quota Share
Cedes a fixed percentage of all losses.

Example:

`40% Quota Share`

---

#### Surplus Share
Cedes losses above a retention amount, subject to policy limits.

Example:

`Retention of $100k per policy`

---

## Planned Features / Roadmap

Currently in development:

- **Catastrophe Excess of Loss (Cat XL)**
  - Event-based catastrophe clustering
  - Event frequency simulation
  - Event severity simulation
  - Per-occurrence reinsurance pricing

Future enhancements:

- Aggregate Excess of Loss / Stop Loss
- Multi-layer reinsurance towers
- Reinstatement premium calculations
- Pricing metrics (Expected Loss Cost, ROL, etc.)
- Catastrophe event timestamp / hours clause simulation
- Overdispersed frequency models (Negative Binomial)

---

## Project Structure

```bash
reinsurance_pricing_project/
│
├── main.py
│
├── src/
│   ├── simulate.py
│   ├── treaties.py
│   ├── plotting.py
│   └── reporting.py
│
├── requirements.txt
└── README.md
```

---

## Example Assumptions

Example simulation assumptions:

- Claim frequency: 100 claims/year
- Average claim severity: $35,000
- Claim severity CV: 1.3
- Average policy limit: $250,000
- Policy limit CV: 1.8
- Simulation horizon: 10,000 years

---

## Example Output

The model produces:

- Summary statistics:
  - Mean
  - Variance
  - Standard deviation
  - Percentiles

- Treaty-specific ceded loss summaries

- Histograms for:
  - Gross losses
  - Ceded losses
  - Triggered ceded losses

---

## Technologies Used

- Python
- NumPy
- Matplotlib

---

## How to Run

Clone the repository:

```bash
git clone https://github.com/yourusername/reinsurance_pricing_project.git
cd reinsurance_pricing_project
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

---

## Why I Built This

I built this project to deepen my understanding of actuarial pricing and reinsurance structures while applying probability, statistics, and simulation techniques in a practical setting.

My interests include:

- Reinsurance pricing
- Catastrophe modeling
- Loss reserving
- Risk analytics
- Property & Casualty actuarial science# reinsurance-pricing-model
