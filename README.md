# ActuCore
### Actuarial Insurance Management System | Version 1.0

ActuCore is an educational actuarial analytics platform
designed to demonstrate the practical application of
financial mathematics, actuarial science, insurance
principles and Python programming.

## Project Objectives

- Manage insurance policy records.
- Apply actuarial insurance pricing methodologies.
- Analyse insurance claims and outstanding liabilities.
- Calculate illustrative insurance loss ratios.
- Visualise insurance portfolio performance.

## Key Features

### 1. Portfolio Dashboard

- Total and active policy monitoring
- Annual premium and sum insured analysis
- Claims performance indicators
- Interactive portfolio distribution charts
- Financial performance visualisation

### 2. Policy Management

- Register new insurance policies
- Search and filter registered policies
- Update policy information
- Delete eligible insurance policies
- Visualise policy portfolio distributions

### 3. Actuarial Premium Calculator

- Claim frequency
- Claim severity
- Pure premium
- Risk loading
- Expense loading
- Target profit margin
- Gross annual premium
- Interactive premium allocation charts

### 4. Claims Analytics

- Register insurance claims
- Analyse reported and paid claims
- Calculate outstanding claims
- Filter claims by insurance type and date
- Interactive loss ratio gauge
- Claims financial performance visualisation

## Actuarial Methodology

The application implements the following simplified
actuarial calculations:

### Claim Frequency

Frequency = Number of Claims / Exposure

### Claim Severity

Severity = Total Claim Amount / Number of Claims

### Pure Premium

Pure Premium = Frequency × Severity

### Risk Loading

Risk Loading = Pure Premium × Risk Loading Rate

### Gross Premium

Gross Premium =
(Pure Premium + Risk Loading) /
(1 − Expense Rate − Profit Margin)

### Outstanding Claims

Outstanding Claims = Reported Claims − Paid Claims

### Illustrative Loss Ratio

Loss Ratio =
(Reported Claim Amount / Earned Premium) × 100

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic and actuarial calculations |
| Streamlit | Interactive web interface |
| SQLite | Insurance database management |
| Pandas | Data processing and analysis |
| Plotly | Interactive data visualisation |
| Unittest | Automated calculation testing |
| Visual Studio Code | Development environment |

## Project Structure

```text
ActuCore/
├── .streamlit/
│   └── config.toml
├── modules/
│   ├── __init__.py
│   ├── dashboard.py
│   ├── policy.py
│   ├── premium.py
│   ├── claims.py
│   └── about.py
├── app.py
├── database.py
├── test_premium.py
├── requirements.txt
└── README.md
```

## Installation and Usage

Install the required Python libraries:

```bash
python -m pip install -r requirements.txt
```

Initialise the SQLite database:

```bash
python database.py
```

Run the application:

```bash
python -m streamlit run app.py
```

## Automated Testing

Run the actuarial calculation tests:

```bash
python -m unittest test_premium -v
```

The tests cover:

- Pure premium calculation
- Risk loading calculation
- Gross premium calculation
- Expense and profit allocation
- Zero-claims scenario
- Invalid premium loading rates

## Skills Demonstrated

- Actuarial mathematics
- Insurance pricing
- Risk analysis
- Financial mathematics
- Python programming
- SQL database management
- Data analytics
- Data visualisation
- Software testing
- Web application development

## Future Improvements

- Mortality table-based life insurance pricing
- Claims reserving using the Chain Ladder method
- Stochastic risk modelling
- Monte Carlo simulation
- Insurance profitability analysis
- Advanced actuarial reporting

## Developer

**Janudi Ethmini L.**

Financial Mathematics and Applied Statistics Undergraduate

Sri Lanka Institute of Information Technology (SLIIT)

Aspiring Actuary

## Disclaimer

ActuCore is an educational actuarial portfolio project.

The application uses simplified actuarial models and
hypothetical assumptions. The illustrative loss ratio
excludes IBNR and reserve adjustments.

It is not intended for commercial insurance pricing,
regulatory reporting or professional actuarial advice.