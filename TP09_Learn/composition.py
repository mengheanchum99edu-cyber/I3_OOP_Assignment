'''
    Composition is a strong ownership relationship in which an object creates and manages its components objects.
    For example, a Computer contains CPU and RAM components. In this simplified design, the Computer created these components internally.
'''

class CPU:

    def __init__(self, model):
        self.model = model

class RAM:

    def __init__(self, capacity):
        self.capacity = capacity

class Computer:
    def __init__(self, cpu_model, ram_capacity):
        self.cpu = CPU(cpu_model)
        self.ram = RAM(ram_capacity)

    def show_specs(self):
        print("CPU : ", self.cpu.model)
        print("RAM : ", self.ram.capacity)

computer = Computer("Intel Core i7", 16)
computer.show_specs

'''
Explaination
- Computer creates its CPU and RAM objects
- The components are managed through the Computer object.
- This example illustratesncompositino through ownership
'''
