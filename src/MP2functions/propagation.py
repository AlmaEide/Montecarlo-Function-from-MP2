import numpy as np
from collections.abc import Callable

# I am going to define a function that takes as inputs the input distributions for all the relevant variables as well as the relevant parameters for this distribution. 
# For example if I have a variable which is normal distributed the function will need the mean and the standard deviation. 
# The function will also need the evaluating function I want to use on the input variables in order to produce the output distribution.
# The function will then use the given evaluating function on the input distributions and produce the output distribution and return the output distribution. 
# The size of my distrbutions is decided by a last input in my distribution which I will denote n_samples:

def montecarlo(inputs: list[str,float], f: Callable, n_samples: int, seed:int = 42) -> np.ndarray:
    """This function creates arrays with random values corresponding to given input distributions, evaluates a given function f w.r.t these input distributions and returns the output distribution.
    
    Args:
        inputs: 
        Below is the needed input variables for a given input distribution: 
        constant: inputs = ["constant", constant_value]
        normal: inputs = ["normal", mu, sigma]
        poisson: inputs = ["poisson", lambda] 
        empirical: inputs = ["empirical", data]
        uniform: inputs = ["uniform", min, max]

        f: function used on input distribution to create output distributions

        n_samples: Number of samples in output and inout distributions.

        seed: Random seed. Input in the np.random.default_rng() (default is 42).
    
    Returns: samples from output distribution."""

    rng = np.random.default_rng(seed)
    samples = []

    for input in inputs:
        
        distribution = input[0]

        if distribution == "constant":
            part_sample = np.ones(n_samples)*input[1]

        elif distribution == "normal":
            part_sample = rng.normal(loc = input[1], scale= input[2], size=n_samples)

        elif distribution == "poisson":
            part_sample = rng.poisson(lam = input[1], size 