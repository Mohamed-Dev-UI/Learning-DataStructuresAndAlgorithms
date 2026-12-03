# Data Structures and Algorithms Learning

This repository contains my implementation of data structures and algorithms in Python and Kotlin.

## Projects Structure

### My Data Structures
Implementation of fundamental data structures:
- **Stack** - LIFO data structure
- **Queue** - FIFO data structure

**Languages:**
- `My Data Structures/Python/` - Python implementations
  - Stack.py
  - Queue.py
- `My Data Structures/Kotlin/` - Kotlin implementations with Gradle project

### My Algorithms
Implementation of sorting and searching algorithms:
- **Selection Sort** - O(n²) sorting algorithm
- **Insertion Sort** - O(n²) sorting algorithm
- **Bubble Sort** - O(n²) sorting algorithm
- **Linear Search** - O(n) searching algorithm

**Language:**
- `My Algorithms/Python/` - Python implementations

## Running the Code

### Python
```bash
# Navigate to Python folder
cd "My Data Structures/Python"

# Run Python files
python Stack.py
python Queue.py

# Run algorithms
cd "../My Algorithms/Python/Selection Sort"
python main.py
```

### Kotlin
```bash
# Navigate to Kotlin project
cd "My Data Structures/Kotlin/Stack"

# Build with Gradle
./gradlew build

# Run
./gradlew run
```

## Notes
- Focus on understanding how data structures and algorithms work
- Each implementation includes comments explaining the logic
- Practice comparing performance of different approaches