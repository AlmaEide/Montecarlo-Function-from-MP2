import numpy as np
from collections.abc import Callable
from typing import Any

class RandomInput:
    """Basic class for representing random variables""" 
    def sample(self, rng: np.random.Generator, n_samples:int) -> Any:
        ... # leave unspecified - this is going to be different across different kinds of inputs

def montecarlo(
        inputs: list[RandomInput],
        f: Callable,
        n_samples: int,
        rng:np.random.Generator)->np.ndarray:
   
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
    
    #List for samples from input distributions
    input_samples=[]

    for input in inputs:
        samples = input.sample(rng, n_samples)  # Generating samples list for every input variable
        input_samples.append(samples)
    
    output = f(*input_samples)

    return output