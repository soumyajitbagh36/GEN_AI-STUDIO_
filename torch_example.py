import torch
import torch.nn as nn
rnn=nn.RNN(input_size=10, hidden_size=20, num_layers=1, batch_first=True)
x=torch.randn(5,3,10)
#batch_size=5, sequence_length=3, input_size=10
output,hidden=rnn(x)
print(output.shape)
print(hidden.shape)