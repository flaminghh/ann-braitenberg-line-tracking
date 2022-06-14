#include <iostream>
#include "SimpleNN.h"

using namespace std;

int main(){
  const unsigned int N_OUTPUTS = 2;
  
  
  float n0[] = {1.0f, 2.0f, 3.0f, 4.0f, 5.0f, -0.01f};
  float n1[] = {1.1f, 2.1f, -3.1f, 4.1f, 5.1f, -0.02f};
  float n2[] = {1.0f, 2.0f, 3.0f, 4.0f, 5.0f, -0.01f};
  float n3[] = {1.1f, -2.1f, 3.1f, 4.1f, -5.1f, -0.02f};
  float n4[] = {1.0f, 2.0f, 3.0f, 4.0f, 5.0f, -0.01f};
  float n5[] = {1.1f, 2.1f, 3.1f, -4.1f, 5.1f, -0.02f};
  float n6[] = {1.0f, 2.0f, -3.0f, 4.0f, -5.0f, -0.01f};
  float n7[] = {1.1f, 2.1f, 3.1f, 4.1f, -5.1f, -0.02f};
  float* layer0[] = {n0, n1, n2, n3, n4, n5, n6, n7};
  
  float n00[] = {1.0f, -2.0f, 3.0f, 4.0f, 5.0f, 6.0f, -7.0f, 8.0f, -0.01f};
  float n01[] = {1.1f, 2.1f, -3.1f, 4.1f, 5.1f, 6.1f, 7.1f, -8.1f, -0.02f};
  float* layer1[] = {n00, n01};
  
  float** weights_tmp[] = {layer0, layer1};
  float*** weights = weights_tmp;
  
  SimpleNN nn(2, 5, 8, N_OUTPUTS, weights);
  
  float input[] = {.0001f, .0001f, .0001f, .0001f, .0001f};
  float* res = nn(input);
  for(unsigned int i=0; i<N_OUTPUTS; ++i){
    cout << "Output[" << i << "] = " << res[i] << endl;
  }


  return 0;
}
