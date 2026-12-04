
# Parent class
class MLModel:
    def __init__(self, model_name, learning_rate):
        self.model_name = model_name
        self.learning_rate = learning_rate

    def train(self):
        print(f"Training {self.model_name}...")

    def predict(self, data):
        return None


# Child class 1
class LinearRegression(MLModel):
    def __init__(self, learning_rate):
        super().__init__("Linear Regression", learning_rate)

    def train(self):
        print("Training Linear Regression...")

    def predict(self, data):
        return 125.5


# Child class 2
class DecisionTree(MLModel):
    def __init__(self, learning_rate):
        super().__init__("Decision Tree", learning_rate)

    def train(self):
        print("Training Decision Tree...")

    def predict(self, data):
        return "Class A"


# Child class 3
class NeuralNetwork(MLModel):
    def __init__(self, learning_rate, epochs):
        super().__init__("Neural Network", learning_rate)
        self.epochs = epochs

    def train(self):
        print("Training Neural Network...")

    def predict(self, data):
        return 0.95


# Create objects
linear = LinearRegression(0.01)
tree = DecisionTree(0.05)
neural = NeuralNetwork(0.001, 100)


# Display results
print("========== MACHINE LEARNING MODELS ==========\n")

print(f"Model: {linear.model_name}")
linear.train()
print(f"Prediction: {linear.predict([10, 20, 30])}")

print()

print(f"Model: {tree.model_name}")
tree.train()
print(f"Prediction: {tree.predict([10, 20, 30])}")

print()

print(f"Model: {neural.model_name}")
print(f"Epochs: {neural.epochs}")
neural.train()
print(f"Prediction: {neural.predict([10, 20, 30])}")
