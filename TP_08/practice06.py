
from abc import ABC, abstractmethod


# Abstract Parent Class
class MLModel(ABC):

    @abstractmethod
    def train(self, X, y):
        pass

    @abstractmethod
    def predict(self, X):
        pass


# Linear Regression
class LinearRegression(MLModel):

    def train(self, X, y):
        n = len(X)

        mean_x = sum(X) / n
        mean_y = sum(y) / n

        numerator = sum(
            (X[i] - mean_x) * (y[i] - mean_y)
            for i in range(n)
        )

        denominator = sum(
            (x - mean_x) ** 2 for x in X
        )

        self.slope = numerator / denominator
        self.intercept = mean_y - self.slope * mean_x

        print("Linear Regression training completed!")

    def predict(self, X):
        return [
            self.slope * x + self.intercept
            for x in X
        ]


# Decision Tree (Simplified Regression Tree)
class DecisionTree(MLModel):

    def train(self, X, y):
        sorted_X = sorted(X)
        self.threshold = sorted_X[len(X) // 2]

        left = [y[i] for i in range(len(X))
                if X[i] < self.threshold]

        right = [y[i] for i in range(len(X))
                 if X[i] >= self.threshold]

        self.left_mean = sum(left) / len(left)
        self.right_mean = sum(right) / len(right)

        print("Decision Tree training completed!")

    def predict(self, X):
        return [
            self.left_mean if x < self.threshold
            else self.right_mean
            for x in X
        ]


# Neural Network (Simplified One-Neuron Model)
class NeuralNetwork(MLModel):

    def train(self, X, y):
        self.weight = 0
        self.bias = 0
        learning_rate = 0.01

        for epoch in range(1000):
            predictions = [
                self.weight * x + self.bias for x in X
            ]

            dw = sum(
                (predictions[i] - y[i]) * X[i]
                for i in range(len(X))
            ) / len(X)

            db = sum(
                predictions[i] - y[i]
                for i in range(len(X))
            ) / len(X)

            self.weight -= learning_rate * dw
            self.bias -= learning_rate * db

        print("Neural Network training completed!")

    def predict(self, X):
        return [
            self.weight * x + self.bias for x in X
        ]


# Polymorphic Function
def run_model(model):

    X_train = [1, 2, 3, 4, 5]
    y_train = [2, 4, 6, 8, 10]

    X_test = [6, 7, 8]

    print("\nModel:", model.__class__.__name__)

    model.train(X_train, y_train)

    predictions = model.predict(X_test)

    print("Test Data:", X_test)
    print("Predictions:", predictions)


# Create Objects
models = [
    LinearRegression(),
    DecisionTree(),
    NeuralNetwork()
]


# Run All Models
for model in models:
    run_model(model)
