# Custom CSV Reader and Writer (From Scratch)

## Overview

This project implements a custom CSV reader and writer in Python without using the built-in `csv` module for parsing logic. The objective is to understand how CSV files are parsed at a low level, including handling of quoted fields, escaped characters, and streaming large files efficiently.

## Features

* Custom CSV reader implemented using a state-based parser
* Supports quoted fields, embedded commas, escaped quotes, and newlines
* Streaming iterator design (does not load the entire file into memory)
* Custom CSV writer with proper escaping rules
* Performance benchmarking against Python's built-in `csv` module

## Project Structure

```
custom_csv_parser/
│
├── custom_csv.py        # Custom CSV reader and writer
├── test_reader.py       # Functional correctness test
├── generate_data.py     # Large CSV data generator
├── benchmark.py         # Performance benchmarking
├── sample.csv           # Sample test data
└── README.md
```

## Usage Example

```python
from custom_csv import CustomCsvReader

reader = CustomCsvReader("sample.csv")
for row in reader:
    print(row)
```

## Benchmark Setup

* Dataset size: 10,000 rows × 5 columns
* Environment: Python 3.x on Windows
* Benchmark method: `timeit` with 3 iterations

## Benchmark Results

```
Custom CSV Reader Time: 0.85 seconds
Python CSV Reader Time: 0.03 seconds
```

## Performance Analysis

The custom CSV reader is slower than Python's built-in `csv` module because it is implemented purely in Python, while the standard library CSV parser is written in optimized C code. Despite the performance difference, the custom implementation demonstrates a correct and robust approach to CSV parsing and provides insight into how CSV parsers handle complex edge cases internally.

## Conclusion

This project demonstrates a practical understanding of file I/O, iterator-based streaming, state-machine parsing, and performance trade-offs. It highlights the benefits of optimized standard libraries while showcasing the complexity involved in implementing data parsers from scratch.
