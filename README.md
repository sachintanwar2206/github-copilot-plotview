# GitHub Copilot Tracker

This project is designed to collect, analyze, and visualize metrics related to GitHub Copilot usage. It consists of two main components:

- **Metrics Collector Function**: A Python Azure Function that collects and processes Copilot usage metrics.
- **Dashboard and Savings**: A Power BI dashboard (`Dashboard and Savings.pbix`) for visualizing the collected metrics.

---

## Project Structure

```
.
├── Dashboard and Savings.pbix   # Power BI dashboard for KPI visualization
├── LICENSE                           # Project license
└── Metrics Collector Function/       # Azure Function for metrics collection
    ├── function_app.py               # Main function app code
    ├── host.json                     # Azure Functions host configuration
    └── requirements.txt              # Python dependencies
```

---

## 1. Metrics Collector Function

A Python-based Azure Function that collects metrics from GitHub Copilot and prepares them for analysis.

### Key Files
- `function_app.py`: Main logic for the Azure Function.
- `host.json`: Azure Functions host configuration.
- `requirements.txt`: Python dependencies for the function.

### Setup & Deployment
1. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
2. Deploy to Azure Functions (or run locally with the Azure Functions Core Tools).

---

## 2. Dashboard and Savings

A Power BI dashboard (`Dashboard and Savings.pbix`) to visualize the metrics collected by the function. Open this file in Power BI Desktop to explore and customize the dashboard.

### Power BI Report Pages

The report consists of two main pages:

#### 1. Dashboard
- **Overview of Key Metrics:** Presents high-level KPIs such as Copilot usage, adoption trends, and productivity impact.
- **Visualizations:** Includes charts and graphs for quick insights into Copilot activity, user engagement, and feature utilization.
- **Purpose:** Helps stakeholders monitor overall performance and adoption at a glance.

<img src="dashboard.png" alt="Dashboard overview showing key metrics and visualizations" width="50%">

#### 2. Savings
- **Cost and Time Savings Analysis:** Focuses on quantifying the benefits of using GitHub Copilot.
- **Visualizations:** Displays estimated time saved, cost reductions, and efficiency improvements attributed to Copilot usage.
- **Purpose:** Demonstrates the value delivered by Copilot in terms of resource and cost optimization.

<img src="savings.png" alt="Savings analysis showing cost and time savings from GitHub Copilot usage" width="50%">

## Getting Started


1. Clone the repository:
   ```powershell
   git clone https://github.com/sachintanwar2206/github-copilot-plotview.git
   ```
   2. Copy the `.env.example` file in the `Metrics Collector Function` folder to `.env` and update it with your real values:
      ```powershell
      cd "Metrics Collector Function"
      copy .env.example .env
      # Open .env in your editor and fill in the required values
      ```

      The `.env` file should contain the following keys:

      | Key                   | Example Value                | Description                                 |
      |-----------------------|-----------------------------|---------------------------------------------|
      | GITHUB_TOKEN          | ghp_xxxxxxxx                 | Your GitHub personal access token           |
      | GITHUB_ENTERPRISE     | my-enterprise                | Your GitHub Enterprise name                 |
      | STORAGE_ACCOUNT_NAME  | mystorageaccount             | Azure Storage account name                  |
      | CONTAINER_NAME        | github-copilot-metrics       | Azure Storage container name                |

      Example `.env` file:
      ```env
      GITHUB_TOKEN=ghp_xxxxxxxx
      GITHUB_ENTERPRISE=my-enterprise
      STORAGE_ACCOUNT_NAME=mystorageaccount
      CONTAINER_NAME=github-copilot-metrics
      ```
3. Set up the Metrics Collector Function as described above.
4. Open `Dashboard and Savings.pbix` in Power BI Desktop to view the dashboard.

---

## License

This project is licensed under the terms of the LICENSE file provided in the repository.

---

## Contributing

Contributions are welcome! Please open issues or submit pull requests for improvements or bug fixes.

---

## Contact

For questions or support, please contact [Sachin Tanwar](https://github.com/sachintanwar2206).
