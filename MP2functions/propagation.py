import numpy as np
from collections.abc import Callable

#I am going to define a function that takes.

def montecarlo(inputs: list, f: Callable, n_samples: int):
    rng = np.random.default_rng(42)
    """If your input distribution is:
        constant: inputs = ["constant", constant_value]
        normal: inputs = ["normal", mu, sigma]
        poisson: inputs = ["poisson", lambda] 
        empirical: inputs = ["empirical", min, max]"""
    
    samples = []

    for input in inputs:
        
        distribution = input[0]

        if distribution == "constant":
            part_sample = np.ones(n_samples)*input[1]

        elif distribution == "normal":
            part_sample = rng.normal(loc = input[1], scale= input[2], size=n_samples)

        elif distribution == "poisson":
            part_sample = rng.poisson(lam = input[1], size = n_samples)

        elif distribution == "empirical":
            part_sample = rng.choice([min, max], size= n_samples, replace=True)

        else:
            print(f"Oh no: You have an error")

        samples.append(part_sample)

        output = f(*samples)










    

    # Evaluate f for all generated samples
    results = f(*samples)

    return np.asarray(results)

