from pathlib import Path

import numpy as np

def load_matrix(file_path: Path):
    with open(file_path, "r", encoding="utf8") as f:
        lines = f.readlines()

        shape_line = tuple([
            [int(part.strip()) for part in line.strip()[1:].strip()[1:-1].split(",")]
            for line in lines if line.strip().startswith("#")][0])
        
        matrix = np.array([list(map(int, line.strip().split())) for line in lines if not line.strip().startswith("#")])

        if matrix.shape != shape_line:
            raise ValueError(f"Matrix shape {matrix.shape} does not match expected shape {shape_line}")
        
    return matrix

if __name__ == "__main__":
    print(load_matrix(Path("../PA3/github/PA3/Dataset/0/input0.raw")))