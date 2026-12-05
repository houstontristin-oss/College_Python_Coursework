import random
import matplotlib.pyplot as plt

data = [99, 10, 22, 55, 78, 45]
for _ in range(100):
    data.append(data[-1])
           
                
plt.plot(data)
plt.ylabel("Random numbers (cumulative)")
plt.show()