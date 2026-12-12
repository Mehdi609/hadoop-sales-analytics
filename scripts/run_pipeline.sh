#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 || $# -gt 2 ]]; then
    echo "Usage: $0 <input.csv> [report.csv]" >&2
    exit 2
fi

INPUT_CSV=$(realpath "$1")
REPORT_CSV=$(realpath -m "${2:-sales_report.csv}")
if [[ ! -f "$INPUT_CSV" ]]; then
    echo "Input CSV not found: $INPUT_CSV" >&2
    exit 2
fi
if [[ "$REPORT_CSV" == "$INPUT_CSV" ]]; then
    echo "Report path must not overwrite the input CSV." >&2
    exit 2
fi
if [[ -z "${HADOOP_STREAMING_JAR:-}" || ! -f "$HADOOP_STREAMING_JAR" ]]; then
    echo "Set HADOOP_STREAMING_JAR to an existing Hadoop Streaming JAR." >&2
    exit 2
fi
if ! command -v hadoop >/dev/null || ! command -v hdfs >/dev/null; then
    echo "Both hadoop and hdfs commands must be available on PATH." >&2
    exit 2
fi

SCRIPT_DIR=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
HDFS_BASE=${HDFS_BASE:-"/user/${USER:-$(id -un)}/hadoop-sales-analytics"}
INPUT_HDFS="$HDFS_BASE/input"
OUTPUT_HDFS="$HDFS_BASE/output"
TEMP_DIR=$(mktemp -d)
trap 'rm -rf "$TEMP_DIR"' EXIT

mkdir -p "$(dirname -- "$REPORT_CSV")"
hdfs dfs -mkdir -p "$INPUT_HDFS"
hdfs dfs -put -f "$INPUT_CSV" "$INPUT_HDFS/sales.csv"
if hdfs dfs -test -e "$OUTPUT_HDFS"; then
    hdfs dfs -rm -r -f "$OUTPUT_HDFS"
fi

hadoop jar "$HADOOP_STREAMING_JAR" \
    -D mapreduce.job.name=hadoop-sales-analytics \
    -files "$SCRIPT_DIR/../src/mapper.py,$SCRIPT_DIR/../src/reducer.py" \
    -mapper "python3 mapper.py" \
    -reducer "python3 reducer.py" \
    -input "$INPUT_HDFS/sales.csv" \
    -output "$OUTPUT_HDFS"

hdfs dfs -getmerge "$OUTPUT_HDFS" "$TEMP_DIR/reducer-output.tsv"
python3 "$SCRIPT_DIR/../src/report.py" "$TEMP_DIR/reducer-output.tsv" "$REPORT_CSV"
printf 'Sales report written to %s\n' "$REPORT_CSV"
