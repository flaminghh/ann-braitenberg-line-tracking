typedef enum {ReLU, HTAN} ACT_FCT;

template<typename T>
T max(T a, T b){
  return a > b ? a : b;
}

template<typename T>
T min(T a, T b){
  return a < b ? a : b;
}

class Neuron{
private:
  const unsigned int N_INPUTS;
  ACT_FCT act_fct;
  float* weights; // last element is offset
  
public:
  Neuron(unsigned int N_INPUTS,
         ACT_FCT act_fct,
         float* weights)
       : N_INPUTS(N_INPUTS),
         act_fct(act_fct),
         weights(weights){
  }
  
  float operator()(float* inputs){
    float sum = 0.0f;
    for(unsigned int i=0; i<N_INPUTS; ++i){
      sum += inputs[i] * weights[i];
    }
    sum += weights[N_INPUTS];
    
    switch(act_fct){
    case ReLU:
      return max(0.0f, sum);
    case HTAN:
      return max(-1.0f, min(1.0f, sum));
    default:
      return 0;
    }
  }
  
  float* operator[](unsigned int i){
    return &(weights[i]);
  }
};

class Layer{
private:
  const unsigned int N_NEURONS;
  Neuron** neurons;
  float* output;
  
public:
  Layer(unsigned int N_INPUTS,
        unsigned int N_NEURONS,
        ACT_FCT act_fct,
        float** weights) // weights[i] contains pointer to float array of size N_INPUTS+1 for neuron i
      : N_NEURONS(N_NEURONS){
    neurons = new Neuron*[N_NEURONS];
    output = new float[N_NEURONS];
    for(unsigned int i = 0; i < N_NEURONS; ++i) {
      neurons[i] = new Neuron(N_INPUTS, act_fct, weights[i]);
    }
  }
  
  ~Layer(){
    for(unsigned int i = 0; i < N_NEURONS; ++i) {
      delete neurons[i];
    }
    delete[] neurons;
    delete[] output;
  }
  
  float* operator()(float* inputs){
    for(unsigned int i=0; i<N_NEURONS; ++i){
      output[i] = (*neurons[i])(inputs);
    }
    return output;
  }
  
  Neuron& operator[](unsigned int i){
    return *neurons[i];
  }
};

class SimpleNN{
private:
  const unsigned int N_LAYERS;  
  Layer** layer;

public:
  SimpleNN(unsigned int N_LAYERS,    // Connection layers == hidden layers +1
           unsigned int N_INPUTS,    // neurons in input layer
           unsigned int N_NEURONS,   // hidden neurons
           unsigned int N_OUTPUTS,   // neurons in output layer
           float*** weights)      // weights[i] contains pointer to weights matrix for layer i
        : N_LAYERS(N_LAYERS){
    layer = new Layer*[N_LAYERS];
    for(unsigned int i = 0; i < N_LAYERS; ++i) {
      if(i == 0) {
        // First layer: input to hidden
        layer[i] = new Layer(N_INPUTS, N_NEURONS, ReLU, weights[i]);
      } else if(i == N_LAYERS - 1) {
        // Last layer: hidden to output
        layer[i] = new Layer(N_NEURONS, N_OUTPUTS, HTAN, weights[i]);
      } else {
        // Hidden layers
        layer[i] = new Layer(N_NEURONS, N_NEURONS, ReLU, weights[i]);
      }
    }
  }
  
  ~SimpleNN(){
    for(unsigned int i = 0; i < N_LAYERS; ++i) {
      delete layer[i];
    }
    delete[] layer;
  }

  float* operator()(float* input){
    float* forward = input;
    for(unsigned int i=0; i<N_LAYERS; ++i){
      forward = (*layer[i])(forward);
    }
    return forward;
  }
  
  Layer& operator[](unsigned int i){
    return *layer[i];
  }

};

float map(float val, float min_in, float max_in, float min_out = 0.0f, float max_out = 1.0f){
  return (val-min_in) * (max_out - min_out) / (max_in - min_in) + min_out;
}

template<typename T>
float* map(T* src, float* dest, unsigned int len, float min_in, float max_in, float min_out = 0.0f, float max_out = 1.0f){
  for(unsigned int i=0; i<len; ++i){
    dest[i] = map((float)src[i], min_in, max_in, min_out, max_out);
  }
  return dest;
}
