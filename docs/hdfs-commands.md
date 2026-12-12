
# HDFS Commands Cheat Sheet

## List Files

    hdfs dfs -ls /

## Create Directory

    hdfs dfs -mkdir -p /sales-analytics/input

## Upload File

    hdfs dfs -put data/raw/sales.csv /sales-analytics/input/

## Read File

    hdfs dfs -cat /sales-analytics/input/sales.csv

## Download File

    hdfs dfs -get /sales-analytics/output/part-00000 results/

## Copy File Within HDFS

    hdfs dfs -cp SOURCE DESTINATION

## Move File

    hdfs dfs -mv SOURCE DESTINATION

## File Size

    hdfs dfs -du -h /sales-analytics

## Available Storage

    hdfs dfs -df -h /

## Check File Blocks

    hdfs fsck /sales-analytics/input/sales.csv -files -blocks -locations

## Cluster Status

    hdfs dfsadmin -report

## Delete File

    hdfs dfs -rm FILE_PATH

## Delete Directory

    hdfs dfs -rm -r DIRECTORY_PATH

Always verify paths before deleting data.

## Important Concepts

- HDFS: distributed filesystem.
- Block: unit of file storage.
- Replication: number of block copies.
- NameNode: metadata management.
- DataNode: block storage.
- Input split: logical unit of MapReduce processing.
