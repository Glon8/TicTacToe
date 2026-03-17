class Neuron:
    def __init__(self, len_inputs):
        self.weights = [random.uniform(-1, 1) for i in range(len_inputs)];
        self.bias = random.uniform(-1, 1);
        self.output = 0.0;

    def trigger(self, inputs):
        calc_weight = sum(w * i for w, i in zip(self.weights, inputs)) + self.bias;

        # SIGMOID - function that clamps the number in between 0 and 1 without
        #           caring for its(number) length.
        # self.output is SIGMOID \/
        self.output = 1/(1 + pow(2.71828, -calc_weight));

        return self.output;

    def get_output(self):
        return self.output;
