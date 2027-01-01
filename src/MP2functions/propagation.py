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
        inputs: List of RandomInput objects, one per argument of f, in the
            same order as f's arguments. Available input types:
                Constant(value)
                Normal(mu, sigma)
                Poisson(lam)
                Empirical(data)    # resamples from measured data (bootstrap)
                Uniform(low, high)
                Model(model - for example exponential)

    f: function used on input distribution to create output distributions

    n_samples: Number of samples in output and input distributions.

    rng: Random number generator used for all inputs, e.g.
            np.random.default_rng(42). Using the same seed gives
            reproducible results.

    Returns: samples from output distribution."""
    
    #List for samples from input distributions
    input_samples=[]

    for input in inputs:
        samples = input.sample(rng, n_samples)  # Generating samples list for every input variable
        input_samples.append(samples)
    
    output = f(*input_samples)

    return output