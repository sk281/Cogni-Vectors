# Cogni-Vectors

Algebraic compression for repetitive and structured data.

Early prototype — highly experimental.

## Description

Cogni-Vectors is a new compression approach that treats data as algebraic structures with cycles and positions. Instead of traditional entropy coding, it maps values to uniques and records positions in cycles, enabling extreme ratios on repetitive data (logs, AI datasets, code, genomics).

Work in progress — feedback and contributions welcome!

## Usage Example

```python
cv = CogniVectors()
cv.add_cycle(0, ["hello", "world", "hello"])
compressed, mapping, uniques = cv.compress()
# ... decompress, etc.