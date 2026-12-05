import csv

import matplotlib.pyplot

plt = matplotlib.pyplot

servings = [3000, 750, 5000, 8000, 2000] #data
flavors = ['Cookie dough', 'Half baked', 'Chocolate', 'Vanilla', 'Mint Choc Chip'] #labels


        
plt.scatter(flavors, servings)
plt.xticks(flavors, rotation=-45)
plt.ylabel("Servings")
plt.xlabel("Flavor")
plt.tight_layout()

plt.show()
