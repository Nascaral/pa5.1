from pathlib import Path
import re
import numpy as np


def load_image_to_matrix(file_path: Path, normalize_to_binary: bool = False):
    """
    Reads a P6 PPM image (saved by the previous snippet) into a Numpy array.
    
    Args:
        file_path: Path to the .raw/.ppm file.
        normalize_to_binary: If True, performs the integer division by 255 
                             to match the C code's logic (returning 0s and 1s).
                             If False, returns standard 0-255 pixel values.
    """
    with open(file_path, "rb") as f:
        # Read the entire file content
        content = f.read()

    # 1. Parse the Header using Regex
    # We look for: P6, optional comments, Width, Height, MaxVal, and the trailing whitespace.
    # Pattern explanation:
    # ^P6\s+           -> Starts with P6 followed by whitespace
    # (?:#.*?\n)* -> Non-capturing group for comments (lines starting with #)
    # \s*(\d+)\s+(\d+) -> Width and Height (integers separated by whitespace)
    # \s+(\d+)         -> MaxVal (integer)
    # \s               -> The single whitespace byte before binary data starts
    header_pattern = rb"^P6\s+(?:#.*?\n)*\s*(\d+)\s+(\d+)\s+(\d+)\s"
    
    match = re.search(header_pattern, content, re.MULTILINE | re.DOTALL)
    
    if not match:
        raise ValueError("Invalid P6 PPM format or header not found.")

    # Extract dimensions from regex groups
    width = int(match.group(1))
    height = int(match.group(2))
    max_val = int(match.group(3)) # Usually 255
    
    # 2. Extract Binary Data
    # The data starts exactly after the regex match ends
    header_end = match.end()
    binary_data = content[header_end:]

    # 3. Convert to Numpy Array
    # Load as uint8 (0-255)
    img_data = np.frombuffer(binary_data, dtype=np.uint8)
    
    # Reshape to (Height, Width, Channels)
    # Note: PPM is stored row-by-row, so (Height, Width) is correct.
    try:
        matrix = img_data.reshape((height, width, 3))
    except ValueError:
        raise ValueError(f"Data size {img_data.size} does not match dimensions {width}x{height}x3")

    # 4. Optional: Match C code behavior (Integer Division)
    if normalize_to_binary:
        # C code: img->data[i] = (int)data[i] / 255;
        # This turns 0-254 -> 0, and 255 -> 1
        matrix = matrix.astype(np.int32) // 255

    return matrix

# --- usage example ---
if __name__ == "__main__":
    # Example usage
    path = Path("../PA5/Dataset/without_strides/1/output.raw")
    
    # Standard image load (0-255)
    image = load_image_to_matrix(path)
    print(f"Loaded Image: {image.shape}, Max Val: {image.max()}")
    
    # C-Compatible matrix load (0-1)
    matrix = load_image_to_matrix(path, normalize_to_binary=True)
    print(f"Loaded Matrix: {matrix.shape}, Unique Vals: {np.unique(matrix)}")

    print(image)
