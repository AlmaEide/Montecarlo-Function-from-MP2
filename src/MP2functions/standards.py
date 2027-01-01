from typing import Self
import numpy as np

class Normal:
    def __init__(self:Self, mean: float, std: float) -> None:
        """Stores mean and std as attributes"""
        self.mean = mean 
        self.std = std

    def sample(self:Self, rng: np.random.Generator, n_samples:int) -> float:
        """Draw random numbers using the provided mean and std by calling the `sample` method"""
        return rng.normal(self.mean, self.std, size=n_samples)

class Uniform:
    def __init__(self:Self, low: float, high: float) -> None:
        """Stores low and high as attributes"""
        self.low = low 
        self.high = high

    def sample(self:Self, rng: np.random.Generator, n_samples:int) -> float:
        """Draw random numbers using the provided low and high by calling the `sample` method"""
        return rng.uniform(self.low, self.high, size=n_samples)

class Poisson:
    def __init__(self:Self, lam:float) -> None:
        """Stores lambda as an attribute"""
        self.lam = lam

    def sample(self:Self, rng: np.random.Generator, n_samples:int) -> float:
        """Draw random numbers using the provided lambda by calling the `sample` method"""
        return rng.poisson(self.lam, size=n_samples)

