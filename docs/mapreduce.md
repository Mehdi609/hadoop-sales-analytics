
# MapReduce Processing

## Definition

MapReduce is a distributed programming model used
to process data through mapping and reduction.

## Mapper

Transforms input records into key-value pairs.

Input:
Laptop,2,8000

Output:
Laptop    16000

Formula:
Revenue = Quantity * Unit Price

## Shuffle & Sort

Hadoop automatically transfers intermediate records
to the appropriate reducers and sorts them by key.

Example:

Laptop    16000
Phone     12000
Laptop     8000

After sorting:

Laptop    16000
Laptop     8000
Phone     12000

## Reducer

Aggregates values associated with each key.

Laptop: 16000 + 8000 = 24000

## Local Testing

    cat data/raw/sales.csv | python3 src/mapper.py | sort | python3 src/reducer.py

## Hadoop Streaming

Allows Hadoop to execute MapReduce programs
written in languages such as Python.

## Automated Execution

    bash scripts/run_pipeline.sh

## Actual Execution Counters

Job ID: job_1797093868928_0002

- Launched map tasks: 2
- Launched reduce tasks: 1
- Map input records: 11
- Map output records: 10
- Shuffled Maps: 2
- Reduce shuffle bytes: 153
- Reduce input groups: 4
- Reduce input records: 10
- Reduce output records: 4
- Failed Shuffles: 0

## Final Results

| Product  | Revenue (MAD) |
|----------|--------------:|
| Keyboard | 2400          |
| Laptop   | 40000         |
| Mouse    | 2100          |
| Phone    | 36000         |

Total revenue: 80500 MAD.

## Conclusion

The Hadoop job completed successfully.
The distributed processing results matched
the local Python test results.
