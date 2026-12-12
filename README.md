# Hadoop Sales Analytics

An end-to-end sales analytics example using Python, Hadoop Streaming, HDFS,
YARN, Pandas, and Bash.

## Pipeline

The CSV input must have these five columns, in this order:
`order_date,product,category,quantity,unit_price`. Each record must fit on one
physical line. `quantity` and `unit_price` must be non-negative numbers.

1. `scripts/run_pipeline.sh` copies the input CSV into HDFS.
2. Hadoop Streaming runs `src/mapper.py` and `src/reducer.py` as a YARN job.
   The mapper emits category, revenue, and quantity; the reducer sums those
   values by category.
3. The runner merges the reducer output locally and `src/report.py` uses Pandas
   to write a category report with revenue share.

Malformed records are skipped and reported to the Hadoop task logs.

## Requirements

- A configured Hadoop cluster with HDFS and YARN, and `hadoop` and `hdfs` on
  `PATH`.
- The Hadoop Streaming JAR path in `HADOOP_STREAMING_JAR`.
- Python 3 and the dependencies in `requirements.txt` installed on the machine
  running the pipeline. Hadoop worker nodes must also have Python 3.

Install the Python dependency with `python3 -m pip install -r requirements.txt`.

## Run

From the repository root:

```bash
export HADOOP_STREAMING_JAR=/path/to/hadoop-streaming.jar
scripts/run_pipeline.sh data/sales.csv [report.csv]
```

The report defaults to `sales_report.csv` in the current directory. Set
`HDFS_BASE` to change the HDFS working directory; it defaults to
`/user/$USER/hadoop-sales-analytics`. Each run replaces that directory's
`output` data. A later run also replaces the input at `input/sales.csv`.

The report contains `category,total_quantity,total_revenue,revenue_share_pct`.
For an empty or zero-revenue result, revenue share is zero.

## Test locally

```bash
python3 -m unittest discover -s tests -v
```

The mapper and reducer can be exercised without a Hadoop cluster:

```bash
python3 src/mapper.py < data/sales.csv | sort -k1,1 | python3 src/reducer.py
```
