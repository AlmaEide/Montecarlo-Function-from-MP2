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




write a little overview of the main things the user would interact with from your package:
- what is your equivalent of the `RandomInput` blueprint?
- what kinds of inputs do you provide and what do they do?
- what is your propagation function and how does it work?

## Minimal Example
construct a little coding example that shows your user how to quickly get started in practice.
Put it in a code-block to render nicely such as:
"```python
from yourpackage import ...

# your example ...
```"
