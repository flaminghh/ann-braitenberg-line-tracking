import torch
import torch.nn as nn
import numpy
import os

class SimpleNN(nn.Module):
  def __init__(self, seed, n_layers, input_size, hidden_size=32, mean=0.0, std=1.0, output_size=2):
    super().__init__()
    self.n_layers = n_layers
    self.input_size = input_size
    self.output_size = output_size
    self.hidden_size = hidden_size
    #torch.use_deterministic_algorithms(True)

    layers = []
    if n_layers == 1:
      layers.append(nn.Linear(input_size, output_size))
    else:
      layers.append(nn.Linear(input_size, hidden_size))
      layers.append(nn.ReLU())
      for i in range(n_layers - 2):
        layers.append(nn.Linear(hidden_size, hidden_size))
        layers.append(nn.ReLU())
      layers.append(nn.Linear(hidden_size, output_size))
    layers.append(nn.Hardtanh(-1, 1))
    
    self.net = nn.Sequential(*layers)
    
    self.setNormalWeights(seed, mean, std)

  def forward(self, x):
    x = self.net(torch.tensor(x).double())
    #x = x.view(x.size(0), -1)
    return tuple(x.detach().numpy())
    
  def setNormalWeights(self, seed, mean=0.0, std=1.0):
    torch.manual_seed(seed)
    for layer in self.net:
      if isinstance(layer, torch.nn.modules.linear.Linear):
        nn.init.normal_(layer.weight, mean, std)
        nn.init.normal_(layer.bias, mean, std)
        
  def printWeights(self):
    print()
    print("Weights:")
    for layer in self.net:
      if isinstance(layer, torch.nn.modules.linear.Linear):
        print("  ",layer.weight.data)
        print("  ",layer.bias.data)
    print()
    
  def getNumWeights(self):
    if self.n_layers == 1:
      return (self.input_size +1) * self.output_size
    else:
      first = (self.input_size +1) * self.hidden_size
      middle = (self.hidden_size+1) * self.hidden_size * (self.n_layers-2)
      last = (self.hidden_size+1) * self.output_size
      return first + middle + last
    
  def getWeights(self):
    weights = []
    for layer in self.net:
      if isinstance(layer, torch.nn.modules.linear.Linear):
        weights.extend(layer.weight.detach().data.numpy().flatten().tolist())
        weights.extend(layer.bias.detach().data.numpy().flatten().tolist())
        
    return weights
    
  def setWeights(self, weights):
    if len(weights) != self.getNumWeights():
      print("Error: Number of weights is ",self.getNumWeights(), " not ", len(weights))
      os._exit(1)
    i = 0
    for layer in self.net:
      if isinstance(layer, torch.nn.modules.linear.Linear):
        n = layer.in_features * layer.out_features
        layer.weight.data = torch.tensor(numpy.array(weights[i:i+n]).reshape(layer.out_features, layer.in_features))
        i = i+n
        
        n = layer.out_features
        layer.bias.data = torch.tensor(numpy.array(weights[i:i+n]).reshape(layer.out_features))
        i = i+n
        
    if i != len(weights):
      print("Internal Error: did not use all weights!")
      os._exit(1)
        
  def save(self, file):
    config = [self.n_layers, self.input_size, self.hidden_size, self.output_size]
    config.extend(self.getWeights())
    numpy.savetxt(file, config)
    print("Saved state to file ",file)

  def loadWeights(self, file):
    data = numpy.loadtxt(file)
    if int(round(data[0])) != self.n_layers:
      print("Error: Layer size of file ",file," (",int(round(data[0])),") does not match ",self.n_layers," layers.")
      os._exit(1)
    if int(round(data[1])) != self.input_size:
      print("Error: Layer size of file ",file," (",int(round(data[1])),") does not match ",self.input_size," inputs.")
      os._exit(1)
    if int(round(data[2])) != self.hidden_size:
      print("Error: Layer size of file ",file," (",int(round(data[2])),") does not match ",self.hidden_size," hidden neurons.")
      os._exit(1)
    if int(round(data[3])) != self.output_size:
      print("Error: Layer size of file ",file," (",int(round(data[3])),") does not match ",self.output_size," outputs.")
      os._exit(1)
    self.setWeights(data[4:])
    print("Loaded state from file ",file)
    
  @staticmethod
  def load(file):
    data = numpy.loadtxt(file)
    ret = SimpleNN(0, int(round(data[0])), int(round(data[1])), int(round(data[2])), 0.0, 1.0, int(round(data[3])))
    ret.setWeights(data[4:])
    return ret
    
  def printCArray(self):
    ret = ""
    
    layer_id = 0
    ret += "// NN\n"
    ret += "unsigned int n_layer = "+str(self.n_layers)+";\n"
    ret += "unsigned int input_size = "+str(self.input_size)+";\n"
    ret += "unsigned int output_size = "+str(self.output_size)+";\n"
    ret += "unsigned int hidden_size = "+str(self.hidden_size)+";\n"
    ret += "\n"
    for layer in self.net:
      if isinstance(layer, torch.nn.modules.linear.Linear):
        weights = layer.weight.data.tolist()
        biases = layer.bias.data.tolist()
        for i,w in enumerate(weights):
          var_name = "weights_layer_"+str(layer_id)+"_neuron_"+str(i)
          ret += "float    "+var_name+"["+str(len(w)+1)+"] = { "
          for j,weight in enumerate(w):
            if j != len(w)-1:
              separator = ", "
            else:
              separator = ",   "+str(biases[i])+"f };\n"
            ret += str(weight)+"f"+separator
            
        ret += "float*   weights_layer_"+str(layer_id)+"["+str(len(weights))+"]          = { "
        for i,w in enumerate(weights):
          var_name = "weights_layer_"+str(layer_id)+"_neuron_"+str(i)
          if i != len(weights)-1:
            separator = ", "
          else:
            separator = " };\n"
          ret += var_name+separator
          
        layer_id += 1
        
    ret += "float**  weights_tmp["+str(self.n_layers)+"]              = { "
    for i in range(self.n_layers):
      if i != self.n_layers-1:
        separator = ", "
      else:
        separator = " };\n"
      ret += "weights_layer_"+str(i)+separator
    ret += "float*** weights                     = weights_tmp;"
    return ret
    
if __name__ == "__main__":
  print("SimpleNN.py is not executable.")
  print("This file contains the class SimpleNN which handles forward pass, save and load simple NNs") 
