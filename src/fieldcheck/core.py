"""Small, readable research-calculation example for the workshop."""

import logging
import math

import numpy as np

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s",
)
logger = logging.getLogger(__name__)
logger.info("Summarized %d jobs", 3)


def ndvi_value(red, nir, quality):
    """
    NDVI calculation for one observation. Calculates ndvi from nir and red 
    value, given the quality is 0.
    
    Parameters
    ----------
    red : float
        red photon count of pixel
    nir : float
        near infrared photon count of pixel
    quality : int
        quality indicator for pixel
    
    Returns
    -------
    ndvi : float
        ndvi value of pixel
        
    Raises
    ------
    ValueError
        if quality is not 0 or 1
    
    """
    # Move the calculation from archive/analysis.py here; return its value.
    # Preserve its existing numerical behavior for now, including its defects.
    if quality not in [0, 1]:
        raise ValueError("quality parameter must be 0 or 1")
    if red + nir == 0:
        value = float("nan")
    # additional queries
    elif quality != 0 or (not 0 <= red <= 1) or (not 0 <= nir <= 1):
        value = float("nan")
    else:
        value = (nir - red) / (nir + red)
    return value


def ndvi(red, nir, quality):
    """
    NDVI calculation for a series of observations. Calculates ndvi from nir and red 
    values. Observations with a quality indicator of 1 are returned as NaN.
    
    Parameters
    ----------
    red : list of floats
        red photon counts of pixel for each observation
    nir : list of floats
        near infrared photon counts of pixel for each observation
    quality : list of int
        quality indicator for pixel for each observation
    
    Returns
    -------
    ndvi : list of floats
        ndvi value of pixel for each observation
        
    Raises
    ------
    ValueError
        if either quality entry is not 0 or 1
    
    """
    red = np.asarray(red, dtype=float)
    nir = np.asarray(nir, dtype=float)
    quality = np.asarray(quality)
    if red.ndim != 1 or nir.shape != red.shape or quality.shape != red.shape:
        raise ValueError("red, nir, and quality must be equally shaped 1-D arrays")
    result = []
    for index in range(len(red)):
        result.append(ndvi_value(red[index], nir[index], quality[index]))
    return np.array(result, dtype=float)


def summarize(values, debug_flag=False):
    """
    Calculate ndvi summary report for a series of observations.
    
    Parameters
    ----------
    values : list of float
        list of ndvi values for a series of observations
    debug_flag : bool
        set to True if function is run in debugging mode
        
    Returns
    -------
    results : dict
        result dictionary containing the total amount of observations (n_total),
        the amount of valid (non-NaN ndvi) observations (n_valid), and the 
        mean ndvi value (mean_ndvi)
        
    Raises
    ------
    ValueError
        if values array / list is not 1-dimensional
    """
    if debug_flag:
        breakpoint()
    values = np.asarray(values, dtype=float)
    if values.ndim != 1:
        raise ValueError("values must be 1-D")
    # Supplied boundary: the extracted loop works with ordinary Python numbers.
    values = values.tolist()
    # Move the finite-value loop and summary calculations here.
    # Return n_total, n_valid, and mean_ndvi in a dictionary.
    # Use None for an empty mean so the supplied CLI can reject that analysis.

    valid_values = []
    for value in values:
        if math.isfinite(value):
            valid_values.append(value)

    if debug_flag:
        breakpoint()

    n_total = len(values)
    # valid_values = [v for v in valid_values if v!=0] # to introduce intentional error
    n_valid = int(sum(~np.isnan(value) for value in valid_values))
    logger.info(
        f"{n_total} values provided. {n_valid} values are valid. {n_total - n_valid} counts are excluded."
    )
    if len(valid_values) == 0:
        mean_ndvi = None
    else:
        mean_ndvi = sum(valid_values) / len(valid_values)

    # results = {'n_total': n_total, 'n_valid': n_valid, 'mean_ndvi': mean_ndvi}
    results = {"n_total": n_total, "n_valid": n_valid, "mean_ndvi": mean_ndvi}
    return results
