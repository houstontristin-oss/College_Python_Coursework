"""
CS 2510 Introduction to Artificial Intelligence
Clayton Cafiero <cbcafier@uvm.edu>

Demonstration of how to plot means with extent of data using Matplotlib.
Note that we use error bars to plot the extent, i.e, the minimum and maximum
y-observations for each corresponding x-value.

For more information, see:

* https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.plot.html
* https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.errorbar.html
"""

from matplotlib import pyplot as plt

xs = [1, 2, 3, 4]
ys = [17.4, 22.9, 30.6, 39.7]
lower_errors = [14.2, 20.1, 28.8, 35.2]
upper_errors = [18.1, 24.3, 34.0, 40.1]

plt.figure(figsize=(10, 6))
plt.errorbar(xs,
             ys,
             yerr=[lower_errors, upper_errors],
             fmt='o',
             capsize=5,
             capthick=1)
plt.xlabel('X values')
plt.ylabel('Y values')
plt.title('X vs Y, with error bars indicating range of data')
plt.xticks(xs)  # Set x-ticks
plt.savefig('plot_demo.png')  # If you save to file, you must do so before calling .show()
plt.show()
