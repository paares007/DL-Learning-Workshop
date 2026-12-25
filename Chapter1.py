import torch

# x = torch.arange(10, dtype=torch.float32)
# print(x)
# print(x.numel())
# print(x.shape)

####################### Initial Values #########################

# x2 = torch.zeros((3, 4))
# print(x2)

# torch.manual_seed(42)
# a = torch.rand((3, 4))
# b = torch.rand((3, 4))

# torch.manual_seed(42)
# c = torch.rand((3, 4))

# print(a)
# print(b)
# print(c) # Since we set the seed to the same value, c will be the same as a.

########################## Tensor Operations #########################

# x = torch.tensor([1.0, 2, 4, 8])
# y = torch.tensor([2.0, 2, 2, 2])

# print(x + y, x -y, x * y, x / y, x ** y)

########################## Tensor Concatenation #########################

x = torch.arange(12, dtype=torch.float32).reshape((3, 4))
y = torch.tensor([[2.0, 1, 4, 8], [3.0, 1, 4, 8], [4.0, 1, 4, 8]])
print(x)
print(y)
z = torch.cat((x, y), dim=1)
print(z)  # Concatenate along rows





