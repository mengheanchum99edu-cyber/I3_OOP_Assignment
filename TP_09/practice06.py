
# ==========================================
# Class 1: Researcher
# ==========================================

class Researcher:

    def __init__(self, name, researcher_id):
        self.name = name
        self.researcher_id = researcher_id


# ==========================================
# Class 2: Dataset
# ==========================================

class Dataset:

    def __init__(self, name, file_path, number_of_records):
        self.name = name
        self.file_path = file_path
        self.number_of_records = number_of_records


# ==========================================
# Class 3: Experiment
# ==========================================

class Experiment:

    def __init__(self, experiment_name, model_name):
        self.experiment_name = experiment_name
        self.model_name = model_name


# ==========================================
# Class 4: DataScienceProject
# ==========================================

class DataScienceProject:

    def __init__(self, project_name):

        self.project_name = project_name

        # Aggregation
        self.researchers = []
        self.datasets = []

        # Composition
        self.experiments = []

    # Add Researcher
    def add_researcher(self, researcher):

        self.researchers.append(researcher)

        print(f"Researcher {researcher.name} added.")

    # Add Dataset
    def add_dataset(self, dataset):

        self.datasets.append(dataset)

        print(f"Dataset {dataset.name} added.")

    # Add Experiment
    def add_experiment(self, experiment_name, model_name):

        experiment = Experiment(
            experiment_name, model_name
        )

        self.experiments.append(experiment)

        print(f"Experiment {experiment_name} added.")

    # Display Project Summary
    def show_project_summary(self):

        print("\n================================")
        print("DATA SCIENCE PROJECT SUMMARY")
        print("================================")

        print("Project Name:", self.project_name)

        # Display Researchers
        print("\n--- Project Researchers ---")

        for researcher in self.researchers:

            print(
                f"Name: {researcher.name}, "
                f"ID: {researcher.researcher_id}"
            )

        # Display Datasets
        print("\n--- Project Datasets ---")

        for dataset in self.datasets:

            print("Dataset Name:", dataset.name)
            print("File Path:", dataset.file_path)
            print("Records:", dataset.number_of_records)
            print("----------------------")

        # Display Experiments
        print("\n--- Project Experiments ---")

        for experiment in self.experiments:

            print("Experiment:", experiment.experiment_name)
            print("Model:", experiment.model_name)
            print("----------------------")


# ==========================================
# CREATE OBJECTS
# ==========================================

# Create Project
project = DataScienceProject("Hotel Booking Analysis")


# Create Researchers
researcher1 = Researcher("Menghean", "R001")
researcher2 = Researcher("John", "R002")
researcher3 = Researcher("Dara", "R003")


# Add Researchers
project.add_researcher(researcher1)
project.add_researcher(researcher2)
project.add_researcher(researcher3)


# Create Datasets
dataset1 = Dataset(
    "Hotel Booking",
    "data/hotel_booking.csv",
    119390
)

dataset2 = Dataset(
    "Customer Satisfaction",
    "data/customer_satisfaction.csv",
    5000
)


# Add Datasets
project.add_dataset(dataset1)
project.add_dataset(dataset2)


# Add Experiments
project.add_experiment(
    "Booking Cancellation Prediction",
    "Logistic Regression"
)

project.add_experiment(
    "Customer Segmentation",
    "K-Means Clustering"
)

project.add_experiment(
    "Hotel Revenue Prediction",
    "Decision Tree"
)


# Display Project Summary
project.show_project_summary()
