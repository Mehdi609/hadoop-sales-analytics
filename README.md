
# Hadoop Sales Analytics

An automated end-to-end data engineering pipeline
for analyzing e-commerce sales using Apache Hadoop.

## Project Overview

This project demonstrates distributed data storage,
data preprocessing, MapReduce processing and
pipeline automation using a single-node Hadoop cluster.

## Business Objective

Calculate total revenue per product from sales
transactions.

Revenue = Quantity × Unit Price

## Technology Stack

- Apache Hadoop 3.5.0
- HDFS
- MapReduce
- YARN
- Hadoop Streaming
- Python
- Pandas
- Bash
- OpenJDK 17
- macOS / Homebrew

## Architecture

```mermaid
flowchart TD
    A[Raw CSV] --> B[Python Preprocessing]
    B --> C[Cleaned CSV]
    C --> D[HDFS Input]
    D --> E[Mapper]
    E --> F[Shuffle and Sort]
    F --> G[Reducer]
    G --> H[HDFS Output]
    H --> I[Local Results]
```

## Project Structure

```text
hadoop-sales-analytics/
├── data/
│   ├── raw/
│   │   └── sales.csv
│   └── processed/
│       └── sales_cleaned.csv
├── docs/
│   ├── architecture.md
│   ├── hadoop-setup.md
│   ├── hdfs-commands.md
│   └── mapreduce.md
├── results/
│   └── revenue_by_product.tsv
├── scripts/
│   └── run_pipeline.sh
├── src/
│   ├── preprocessing.py
│   ├── mapper.py
│   └── reducer.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Configure Hadoop using the instructions in
[Hadoop Setup](docs/hadoop-setup.md).

Create the Python virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Execution

Ensure that HDFS and YARN services are running.

Run the complete pipeline:

    bash scripts/run_pipeline.sh

The pipeline automatically:

1. Cleans and validates raw data.
2. Uploads cleaned data to HDFS.
3. Executes MapReduce using YARN.
4. Downloads the processing results.
5. Displays revenue per product.

## Results

| Product | Revenue (MAD) |
|---------|--------------:|
| Laptop | 40000 |
| Phone | 36000 |
| Keyboard | 2400 |
| Mouse | 2100 |
| **Total** | **80500** |

## Execution Metrics

- Input transactions: 10
- Valid transactions: 10
- Mapper tasks: 2
- Reducer tasks: 1
- Shuffle bytes: 153
- Failed shuffles: 0

## Documentation

- [Architecture](docs/architecture.md)
- [Hadoop Setup](docs/hadoop-setup.md)
- [HDFS Commands](docs/hdfs-commands.md)
- [MapReduce](docs/mapreduce.md)

## Skills Demonstrated

- Distributed data storage
- Data cleaning and validation
- MapReduce programming
- Hadoop Streaming
- YARN resource management
- Bash scripting
- Data pipeline automation
- Technical documentation

## Limitations

This is an educational project using a small
synthetic dataset and a single-node Hadoop cluster.

It demonstrates Big Data concepts but does not
benchmark large-scale distributed performance.

## Future Improvements

- Data quality tests
- Larger datasets
- Revenue analysis by city
- Apache Hive integration
- Apache Spark integration

## Author

Boussoufi EL Mehdi

Engineering Student at EMSI
Data & AI Engineering
