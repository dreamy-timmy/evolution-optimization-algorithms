import numpy as np

def ackley(x):
    x = np.array(x)
    a, b, c = 20, 0.2, 2 * np.pi
    return -a * np.exp(-b * np.sqrt(np.mean(x**2))) - np.exp(np.mean(np.cos(c * x))) + a + np.exp(1)

def rastrigin(x):
    A = 10
    return A*len(x) + sum(element**2 - A*np.cos(2*np.pi*element) for element in x)

# print(rastrigin([100, 100]))

# 2D case only
def holder(x: list):
    assert len(x) == 2
    return - abs(np.sin(x[0]) * np.cos(x[1]) * np.exp(abs(1- np.sqrt(x[0]**2 + x[1]**2)/np.pi)))
