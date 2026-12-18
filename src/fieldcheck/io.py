"""Read a tiny CSV; data validation belongs at the input boundary."""

import csv
from pathlib import Path

import numpy as np


def read_csv(path: Path):
    """
    Read red,nir,quality columns; additional columns such as id are allowed.
    
    Parameters
    ----------
    path : Path
        path to input data file
    
    Returns
    -------
    red : np.array
        array of red photon count of pixel for each observation provided in 
        input data set
    nir : np.array
        array of near infra red photon count of pixel for each observation provided in 
        input data set
    quality : np.array
        array of quality indicator of pixel for each observation provided in 
        input data set
        
    Raises
    ------
    ValueError
        if invalid numeric value is provied in any row of the input data file
    """
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if not {"red", "nir", "quality"}.issubset(reader.fieldnames or []):
            raise ValueError("CSV requires red,nir,quality columns")
        red, nir, quality = [], [], []
        for row_number, row in enumerate(reader, 2):
            try:
                red.append(float(row["red"]))
                nir.append(float(row["nir"]))
                quality.append(int(row["quality"]))
            except (ValueError, TypeError) as exc:
                raise ValueError(
                    f"invalid numeric value on CSV row {row_number}"
                ) from exc
    return np.array(red), np.array(nir), np.array(quality, dtype=int)
