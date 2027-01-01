from typing import Any # import a type hint that allows any kind of variable type
from typing import Self
import numpy as np
from collections.abc import Callable

class RandomInput:
    """Basic class for representing random variables""" 
    def sample(self:Self, rng: np.random.Generator, n_samples:int) -> Any:
        ... # leave unspecified - this is going to be different across different kinds of inputs

#This is in order to be able to define any function like for example exponential:
#def exponential(rng: np.random.Generator) -> float:
#    return rng.exponential(10)
# This can be any function, it just has to take an rng and return a random value. Then we can use model below to sample with this random function.
#inputs = [
#    Model(exponential)
#]

class Model(RandomInput): # By putting `RandomInput` in () we indicate to python that `Model` must follow its blueprint
                          # This is called "inheritance"; `Model` is now a daugther class of `RandomInput`
                          #   and we can use `RandomInput` when we type hint it. 
    def __init__(self:Self, model: Callable[[np.random.Generator], Any]) -> None:
        self.model = model # store the function as an attribute

    def sample(self:Self, rng: np.random.Generator, n_samples:int) -> Any:
        return self.model(rng, size=n_samples) # when asking for a random number, return call the provided model function

    
class Constant:
    def __init__(self:Self, constant: float) -> None:
        # store constant attribute
        self.constant = constant

    def sample(self:Self, rng: np.random.Generator, n_samples:int) -> float:
        # draw random numbers using the provided constant value by calling the `sample` method
        return np.ones(n_samples)*self.constant


class Empirical:
    def __init__(self:Self, data: Any ) -> None:
        # store data as attributes
        self.data = data

    def sample(self:Self, rng: np.random.Generator, n_samples:int) -> float:
        # draw random numbers using the provided data by calling the `sample` method
        return rng.choice(self.data, size=n_samples, replace=True)