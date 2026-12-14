
from abc import ABC, abstractmethod
import math


# ==========================================
# PART A: ABSTRACT PARENT CLASS
# ==========================================

class DataProcessor(ABC):

    def __init__(self, data):
        self.data = data

    @abstractmethod
    def process(self):
        pass

    @abstractmethod
    def summary(self):
        pass

    # Special Method: Display Object
    def __str__(self):
        return f"{self.__class__.__name__}: {self.data}"

    # Special Method: Return Data Size
    def __len__(self):
        return len(self.data)

    # Special Method: Add a Value to Each Element
    def __add__(self, value):
        new_data = [x + value for x in self.data]
        return self.__class__(new_data)

    # Special Method: Multiply Each Element
    def __mul__(self, value):
        new_data = [x * value for x in self.data]
        return self.__class__(new_data)


# ==========================================
# PART B: NUMERICAL PROCESSOR
# ==========================================

class NumericalProcessor(DataProcessor):

    def process(self):

        if len(self.data) == 0:
            raise ValueError("Dataset cannot be empty.")

        total = sum(self.data)
        mean = total / len(self.data)

        minimum = min(self.data)
        maximum = max(self.data)

        # Population Standard Deviation
        variance = sum(
            (x - mean) ** 2 for x in self.data
        ) / len(self.data)

        std = math.sqrt(variance)

        # Min-Max Normalization
        if maximum == minimum:
            normalized = [0.0 for x in self.data]
        else:
            normalized = [
                (x - minimum) / (maximum - minimum)
                for x in self.data
            ]

        # Store Results
        self.results = {
            "Sum": total,
            "Mean": mean,
            "Minimum": minimum,
            "Maximum": maximum,
            "Standard Deviation": std,
            "Normalized Data": normalized
        }

        return self.results

    def summary(self):

        print("\n=== Numerical Data Summary ===")

        for key, value in self.results.items():
            print(f"{key}: {value}")


# ==========================================
# PART B: STATISTICAL PROCESSOR
# ==========================================

class StatisticalProcessor(DataProcessor):

    def process(self):

        if len(self.data) == 0:
            raise ValueError("Dataset cannot be empty.")

        total = sum(self.data)
        mean = total / len(self.data)

        minimum = min(self.data)
        maximum = max(self.data)

        variance = sum(
            (x - mean) ** 2 for x in self.data
        ) / len(self.data)

        std = math.sqrt(variance)

        # Sort Data
        sorted_data = sorted(self.data)

        # Median
        n = len(sorted_data)

        if n % 2 == 0:
            median = (
                sorted_data[n // 2 - 1] +
                sorted_data[n // 2]
            ) / 2
        else:
            median = sorted_data[n // 2]

        # Store Results
        self.results = {
            "Count": len(self.data),
            "Sum": total,
            "Mean": mean,
            "Median": median,
            "Minimum": minimum,
            "Maximum": maximum,
            "Standard Deviation": std
        }

        return self.results

    def summary(self):

        print("\n=== Statistical Data Summary ===")

        for key, value in self.results.items():
            print(f"{key}: {value}")


# ==========================================
# PART C & D: POLYMORPHISM
# ==========================================

def run_processor(processor):

    print("\nProcessing:", processor.__class__.__name__)

    processor.process()

    processor.summary()


# ==========================================
# PART D: CREATE OBJECTS
# ==========================================

data1 = [10, 20, 30, 40, 50]

data2 = [15, 25, 35, 45, 55, 65]

# Create Objects
numerical = NumericalProcessor(data1)

statistical = StatisticalProcessor(data2)


# Run Both Processors
run_processor(numerical)

run_processor(statistical)


# ==========================================
# PART E: SPECIAL METHODS
# ==========================================

print("\n=== Special Methods ===")

# __str__()
print(numerical)

# __len__()
print("Dataset Size:", len(numerical))

# __add__()
new_data = numerical + 10

print("After Addition:", new_data)

# __mul__()
multiplied_data = numerical * 2

print("After Multiplication:", multiplied_data)
