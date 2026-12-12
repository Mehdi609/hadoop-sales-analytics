
# Hadoop Setup on macOS

## Requirements

- macOS Apple Silicon
- Homebrew
- Python 3

## Installation

    brew install hadoop

## Java Configuration

Hadoop uses OpenJDK 17.

In hadoop-env.sh, configure:

    export JAVA_HOME=/opt/homebrew/opt/openjdk@17/libexec/openjdk.jdk/Contents/Home

## Configuration Directory

    $(brew --prefix hadoop)/libexec/etc/hadoop/

## core-site.xml

- fs.defaultFS = hdfs://localhost:9000

## hdfs-site.xml

- dfs.replication = 1
- dfs.namenode.name.dir = file://${user.home}/hadoop-data/namenode
- dfs.datanode.data.dir = file://${user.home}/hadoop-data/datanode

## mapred-site.xml

- mapreduce.framework.name = yarn
- mapreduce.application.classpath = $HADOOP_MAPRED_HOME/share/hadoop/mapreduce/*:$HADOOP_MAPRED_HOME/share/hadoop/mapreduce/lib/*

## yarn-site.xml

- yarn.nodemanager.aux-services = mapreduce_shuffle
- yarn.nodemanager.env-whitelist = JAVA_HOME,HADOOP_COMMON_HOME,HADOOP_HDFS_HOME,HADOOP_CONF_DIR,CLASSPATH_PREPEND_DISTCACHE,HADOOP_YARN_HOME,HADOOP_MAPRED_HOME

## Initialize HDFS

    mkdir -p ~/hadoop-data/{namenode,datanode}
    hdfs namenode -format

WARNING: Format only during initial installation.
Do not format an existing filesystem.

## Start Services

    hdfs --daemon start namenode
    hdfs --daemon start datanode
    hdfs --daemon start secondarynamenode
    yarn --daemon start resourcemanager
    yarn --daemon start nodemanager

## Verify Services

    jps
    hdfs dfsadmin -report
    yarn node -list

## Dashboards

- HDFS: http://localhost:9870
- YARN: http://localhost:8088

## Stop Services

    yarn --daemon stop nodemanager
    yarn --daemon stop resourcemanager
    hdfs --daemon stop secondarynamenode
    hdfs --daemon stop datanode
    hdfs --daemon stop namenode

## Known Warning

NativeCodeLoader warnings may appear on macOS.
Hadoop uses Java implementations where available.
This warning did not prevent our pipeline from running.
