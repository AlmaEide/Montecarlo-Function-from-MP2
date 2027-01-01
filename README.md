# Alma's Python Package for Ease-of-use Uncertainty Propagation

## Why this exists
This uncertainty propagation package is useful for finding uncertainties on output values for many different types of input distribution and any given function of the inputs. One of the advantages of this package is that it is build on monte carlo simulation and does thereby not have the limitations of the propagation law: the assumption that the input errors are Gaussian, very small and independent. Antoher advantage is that you can get the entire output distribution with my package and thereby get more information than simply an standard deviation - you can see if there is a skew fx. Another advantage is that there is not derivatives need to be analytically computed.

## Installation
To install my package you need to clone my repository to a folder on your laptop writing 'git clone [<link>]' (My link is: https://github.com/AlmaEide/Montecarlo-Function-from-MP2.git) in the terminal in fx Visual Studio Code. Then, you need to activate some conda environment of your choice, navigate to the folder containing the downloaded 'pyproject.toml' and install the package using the "pip install -e ." command. You can now use the package whenever you're using the chosen conda environment :)).

## Main API

I have a class of RandomInput that is a sort of template of a sample function with inputs rng (some numpy random generator) and n_samples (the size of the distribution).
I provide the following types of input distributions:
- Normal (creates a normal distributed input distribution)
- Poisson (creates a poisson distributed input distribution)
- Uniform (creates an uniform input distribution between two given limits)
- Constant (creates an input distribution consisting of only one specific value)
- Empirical (creates an input distribution consisting of randomnly chosen values from a given datalist)
- Model (creates an input distribution in a way that you want following the RandomInput template)

My propagation function is a Monte Carlo simulation.
It samples input distributions, uses some given function on the input distributions and returns the resultning output distribution.

## Minimal Example
You can quickly get started by using the setup of this example with a pendulum:
```python
from MP2functions.propagation import montecarlo
from MP2functions.standards import Normal
import numpy as np

#Define your function:
def g_func(L, T):
    g=4 * np.pi**2 * L / T**2
    return g

#Random number generator
rng = np.random.default_rng(42)

#Measurements: L = 1.00 ± 0.01 m, T = 2.01 ± 0.02 s
g_samples = montecarlo(
    inputs=[Normal(1.00, 0.01),    # L
            Normal(2.01, 0.02)],   # T
    f=g_func,
    n_samples=10000,
    rng=rng,
)

print(f"g = {np.mean(g_samples):.3f} ± {np.std(g_samples):.3f} m/s^2")```