import numpy as np

# Vectors
a = np.array([2, 4])
b = np.array([3, 5])

# Dot product
dot_product = np.dot(a, b)
print("Dot Product:", dot_product)  # Output: 26

def main():
    # Vectors
    a = np.array([2, 4])
    b = np.array([3, 5])

    # Dot product
    dot_product = np.dot(a, b)
    print("Dot Product:", dot_product)  # Output: 26
    
if __name__ == "__main__":
    # This block will only execute when the script is run directly,
    # not when it is imported as a module into another script.
    main()