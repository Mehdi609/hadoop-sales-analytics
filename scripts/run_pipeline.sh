#!/bin/bash

set -euo pipefail

# Project root directory
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

# Configuration
PYTHON="$ROOT/.venv/bin/python3"

STREAMING_JAR="$(brew --prefix hadoop)/libexec/share/hadoop/tools/lib/hadoop-streaming-3.5.0.jar"

HDFS_INPUT="/sales-analytics/processed"
HDFS_OUTPUT="/sales-analytics/output-$(date +%Y%m%d-%H%M%S)"

echo "================================"
echo "HADOOP SALES ANALYTICS PIPELINE"
echo "================================"

# Step 1: Data preprocessing
echo "[1/5] Data preprocessing..."

"$PYTHON" src/preprocessing.py

# Step 2: Upload cleaned data to HDFS
echo "[2/5] Uploading data to HDFS..."

hdfs dfs -mkdir -p "$HDFS_INPUT"

hdfs dfs -put -f data/processed/sales_cleaned.csv "$HDFS_INPUT/"

# Step 3: Execute MapReduce
echo "[3/5] Running MapReduce..."

hadoop jar "$STREAMING_JAR" \
    -D mapreduce.job.name=SalesAnalytics \
    -D mapreduce.job.reduces=1 \
    -files src/mapper.py,src/reducer.py \
    -mapper "$PYTHON mapper.py" \
    -reducer "$PYTHON reducer.py" \
    -input "$HDFS_INPUT/sales_cleaned.csv" \
    -output "$HDFS_OUTPUT"

# Step 4: Download results
echo "[4/5] Downloading results..."

mkdir -p results

hdfs dfs -get -f \
    "$HDFS_OUTPUT/part-00000" \
    results/revenue_by_product.tsv

# Step 5: Display results
echo "[5/5] Final results..."

cat results/revenue_by_product.tsv

echo "================================"
echo "PIPELINE COMPLETED SUCCESSFULLY"
echo "HDFS output: $HDFS_OUTPUT"
echo "================================"
