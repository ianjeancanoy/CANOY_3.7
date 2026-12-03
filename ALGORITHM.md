# Algorithm for the Sorting Process: Insertion Sort

**Full Name:** IAN JEN CANOY

## Step 1 - Build the unsorted array
1. START.
2. Store the full name: `IAN JEN CANOY`.
3. Split the full name into names: `IAN`, `JEN`, `CANOY`.
4. For each name:
   - If the name contains a symbol (not a letter), **exclude** it.
   - Otherwise, for each letter: if it is not yet in the array, add it. If it is already there, **discard** it (duplicate).
5. Result - **Unsorted array:** `['I', 'A', 'N', 'J', 'E', 'C', 'O', 'Y']`

## Step 2 - Insertion Sort (A to Z)
1. Copy the unsorted array into the sorted array.
2. Start at `i = 1` (the first element is already considered sorted).
3. Set `key = array[i]` and `j = i - 1`.
4. While `j >= 0` and `array[j] > key`: move `array[j]` one place to the right, then `j = j - 1`.
5. Put `key` at `array[j + 1]`.
6. Increase `i` by 1; repeat steps 3-5 until `i` passes the last index.
7. Result - **Sorted array:** `['A', 'C', 'E', 'I', 'J', 'N', 'O', 'Y']`
8. END.

## Pseudocode
```
FULL_NAME = "IAN JEN CANOY"
unsorted = []
FOR each name IN split(FULL_NAME):
    IF name has a symbol: SKIP name
    FOR each letter IN name:
        IF letter NOT IN unsorted: APPEND letter

sorted = COPY(unsorted)
FOR i = 1 TO length(sorted) - 1:
    key = sorted[i]
    j = i - 1
    WHILE j >= 0 AND sorted[j] > key:
        sorted[j + 1] = sorted[j]
        j = j - 1
    sorted[j + 1] = key

PRINT unsorted, sorted
```

## Trace
| Pass | Array after pass |
|------|------------------|
| start | I A N J E C O Y |
| i=1 (A) | A I N J E C O Y |
| i=2 (N) | A I N J E C O Y |
| i=3 (J) | A I J N E C O Y |
| i=4 (E) | A E I J N C O Y |
| i=5 (C) | A C E I J N O Y |
| i=6 (O) | A C E I J N O Y |
| i=7 (Y) | A C E I J N O Y |
