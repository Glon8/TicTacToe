from neuron import Neuron;

class Layer:
    def __init__(self, len_inputs, len_neurons):
        self.neurons = [Neuron(len_inputs) for i in range(len_neurons)];

    def trigger(self, iputs):
        return [n.trigger(inputs) for i in self.neurons];
