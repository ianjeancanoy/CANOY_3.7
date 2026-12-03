"""
Assessment 3.7: Sorting Algorithms
Full Name : IAN JEN CANOY
Sort used : Insertion Sort

Rules
-----
1. Build an array from the letters of the full name (unsorted array).
2. Duplicate letters are discarded (first occurrence is kept).
3. Names with symbols are excluded (only letters A-Z are accepted;
   spaces just separate the names).
4. Sort the array with Insertion Sort (sorted array).
"""

FULL_NAME = "IAN JEN CANOY"


def build_unsorted_array(full_name):
    """Return a list of unique letters in the order they first appear.

    - Any name that contains a symbol/digit is excluded entirely.
    - Duplicate letters are discarded.
    """
    unsorted_array = []
    for name in full_name.split():              # IAN, JEN, CANOY
        if not name.isalpha():                  # contains a symbol -> exclude
            print(f"Excluded (has symbol): {name}")
            continue
        for letter in name.upper():
            if letter not in unsorted_array:    # discard duplicates
                unsorted_array.append(letter)
    return unsorted_array


def insertion_sort(array):
    """Sort a COPY of the array in ascending (A-Z) order using Insertion Sort."""
    sorted_array = array[:]                     # keep the unsorted array untouched
    for i in range(1, len(sorted_array)):
        key = sorted_array[i]                   # element to insert
        j = i - 1
        while j >= 0 and sorted_array[j] > key: # shift larger letters right
            sorted_array[j + 1] = sorted_array[j]
            j -= 1
        sorted_array[j + 1] = key               # place key in its position
    return sorted_array


def main():
    print(f"Full Name       : {FULL_NAME}")
    unsorted_array = build_unsorted_array(FULL_NAME)
    sorted_array = insertion_sort(unsorted_array)
    print(f"Unsorted array  : {unsorted_array}")
    print(f"Sorted array    : {sorted_array}")


if __name__ == "__main__":
    main()
