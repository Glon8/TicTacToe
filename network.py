from layer import Layer;

class Network:
    def __init__(self, len_layers):
        self.layers = [];

        for i in range(len(len_layers) - 1):
            self.layers.append(Layer(len_layers[i], len_layers[i+1]));

    def trigger(self, inputs):
        for layer in self.layers:
            inputs = layer.trigger(inputs);

        # Check Required!!!! returns an array need to fetch one...
        # Ans: max?

        ind = inputs.indexOf(Math.max(...inputs));

        keys = ['a1', 'a2', 'a3',
                'b1', 'b2', 'b3',
                'c1', 'c2', 'c3',];

        return keys[ind];
