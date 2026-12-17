# -*- coding: utf-8 -*-
"""
Created on Thu Dec 17 16:12:36 2026

@author: grue_mj
"""

import pytest
from fieldcheck import core, ndvi_value
import numpy as np

def test_tinyrows():
    assert ndvi_value(0.2, 0.6, 0) == pytest.approx(0.5)
    assert ndvi_value(0.6, 0.2, 0) == pytest.approx(-0.5)
    assert ndvi_value(0.3, 0.3, 0) == pytest.approx(0.0)
    assert ndvi_value(0.0, 0.8, 0) == pytest.approx(1.0)
    assert np.isnan(ndvi_value(0.0, 0.0, 0))
    assert np.isnan(ndvi_value(np.nan, 0.4, 0))
    assert np.isnan(ndvi_value(0.2, 0.8, 1))
    assert np.isnan(ndvi_value(1.2, 0.4, 0))
