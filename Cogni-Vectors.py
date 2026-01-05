from collections import defaultdict

class CogniVectors:
    def __init__(self):
        # value → cycle → list of positions
        self.graph = defaultdict(lambda: defaultdict(list))
        self.uniques = {}  # unique index → value (for decompression)

    def add_cycle(self, cycle_num, sequence):
        """Add a sequence (cycle)"""
        for position, value in enumerate(sequence):
            self.graph[value][cycle_num].append(position)

    def compress(self):
        """Build compressed representation"""
        unique_index = 0
        compressed = []
        mapping = {}  # value → unique_index

        for value in self.graph:
            if value not in mapping:
                mapping[value] = unique_index
                self.uniques[unique_index] = value
                unique_index += 1

            for cycle, positions in self.graph[value].items():
                for pos in positions:
                    compressed.append((mapping[value], cycle, pos))

        return compressed, mapping, self.uniques

    def decompress(self, compressed, uniques):
        """Reconstruct original sequences per cycle"""
        sequences = defaultdict(list)
        for uniq_idx, cycle, pos in compressed:
            value = uniques[uniq_idx]
            sequences[cycle].append((pos, value))
        
        reconstructed = {}
        for cycle in sequences:
            # Sort by position within the cycle
            items = sorted(sequences[cycle], key=lambda x: x[0])
            reconstructed[cycle] = [val for pos, val in items]
        
        return reconstructed


# Example usage
cv = CogniVectors()
cv.add_cycle(0, ["hello", "world", "hello", "hello"])
cv.add_cycle(1, ["world", "hello"])

compressed, mapping, uniques = cv.compress()
print("Compressed:", compressed)
print("Uniques:", uniques)
print("Mapping:", mapping)

reconstructed = cv.decompress(compressed, uniques)
print("Reconstructed cycle 0:", reconstructed[0])
print("Reconstructed cycle 1:", reconstructed[1])