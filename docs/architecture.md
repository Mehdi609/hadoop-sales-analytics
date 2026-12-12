# Project Architecture

## Objective

Build an automated data pipeline using Hadoop to
calculate total sales revenue per product.

## Technology Stack

- Hadoop 3.5.0
- HDFS
- MapReduce
- YARN
- Hadoop Streaming
- OpenJDK 17
- Python 3
- Pandas
- Bash
- macOS Apple Silicon
- Homebrew

## Data Flow

Raw CSV
    ↓
Data Preprocessing (Pandas)
    ↓
Cleaned CSV
    ↓
HDFS Ingestion
    ↓
Mapper
    ↓
Shuffle & Sort
    ↓
Reducer
    ↓
HDFS Output
    ↓
Local Business Results

## Components

### HDFS
Stores input data and processing results.

### NameNode
Manages filesystem metadata and block locations.

### DataNode
Stores actual data blocks.

### YARN
Manages resources and application execution.

### Mapper
Calculates revenue for each transaction.

### Shuffle & Sort
Transfers and groups intermediate records by product.

### Reducer
Calculates total revenue per product.

## Deployment

Single-node pseudo-distributed Hadoop cluster
running natively on macOS.

HDFS replication factor: 1.

## Automation

The run_pipeline.sh script automates preprocessing,
ingestion, MapReduce execution and results extraction.
