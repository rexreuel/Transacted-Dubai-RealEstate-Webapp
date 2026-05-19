# Transacted — Dubai Real Estate Analytics

Transacted is a specialized data analytics and visualization platform designed to transform raw Dubai property transaction data into actionable market insights. Developed for academic purposes, this application demonstrates the practical application of data science in the real estate sector, focusing on transparency and market efficiency.

## 📊 Project Overview

The platform provides a comprehensive suite of tools for investors, researchers, and students to analyze the Dubai property market using live-style data from the Dubai Land Department (DLD).

### Key Features

*   **Real-Time Search**: Instant lookup for specific buildings, projects, or communities.
*   **Market Trends**: Macro-level analysis of transaction volumes, price-per-square-foot averages, and the off-plan vs. ready property split.
*   **Area Comparison**: Side-by-side KPI analysis of two different Dubai communities (e.g., Dubai Marina vs. Business Bay).
*   **ROI Calculator**: An estimation tool for potential rental yields and investment returns based on standard market benchmarks.
*   **Admin Dashboard**: A secure interface for managing and updating the backend CSV dataset.

## 🛠️ Technology Stack

*   **Language**: Python 3.x
*   **Framework**: Streamlit (Web Application Layer)
*   **Data Analysis**: Pandas (Data cleaning, filtering, and aggregation)
*   **Visualizations**: Plotly Express & Graph Objects (Interactive charts)
*   **Styling**: Custom CSS (Glassmorphism & Dark Mode UI)

## 📂 Project Structure

```text
Transacted/
├── app.py                      # Main Streamlit application and logic
├── transactions-2026-03-05.csv  # Core dataset (DLD Transactions)
└── README.md                   # Project documentation
```

## 🚀 Getting Started

### Prerequisites

Ensure you have Python installed. It is recommended to use a virtual environment.

### Installation

1. Clone or download the project files.
2. Install the required dependencies:
   ```bash
   pip install streamlit pandas plotly
   ```

### Running the App

Execute the following command in your terminal:
```bash
python3 -m streamlit run app.py
```

## 📈 Methodology

1.  **Data Ingestion**: The system loads transactional data from CSV format.
2.  **Preprocessing**: Data is cleaned by removing outliers (extreme prices/areas) and normalizing units (converting square meters to square feet).
3.  **Analytics Layer**: The app calculates medians, means, and growth rates dynamically based on user filters.
4.  **Visualization**: Complex data points are mapped to interactive bar charts, area graphs, and pie charts for easier interpretation.

## 📝 Author

**Rex Reuel**
BSc (Hons) Computing
SEC 6201 Undergraduate Project
Dubai, UAE
