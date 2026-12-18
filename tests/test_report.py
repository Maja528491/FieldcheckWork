# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 09:35:42 2026

@author: grue_mj
"""

import json

import numpy as np
import pytest

from fieldcheck.cli import main as ndvi_report
from fieldcheck.core import ndvi_value


def test_json_report(tmp_path):
    output = tmp_path / "report.json"
    # ndvi_report(['../src/fieldcheck/cli.py', '../data/tiny.csv', '--output', output])
    # ndvi_report(['input', '../data/tiny.csv', '--output', output])
    ndvi_report(["./data/tiny.csv", "--output", str(output)])
    text = output.read_text()
    result = json.loads(text)
    assert result["n_total"] == 8
    assert result["n_valid"] == 4
    assert result["mean_ndvi"] == 0.25


@pytest.mark.parametrize(
    "values,expected",
    [
        ([0.2, 0.6, 0], 0.5),
        ([0.6, 0.2, 0], -0.5),
        ([0.3, 0.3, 0], 0.0),
        ([0.0, 0.8, 0], 1.0),
        ([0.0, 0.0, 0], np.nan),
        ([np.nan, 0.4, 0], np.nan),
        ([0.2, 0.8, 1], np.nan),
        ([1.2, 0.4, 0], np.nan),
    ],
)
def test_tinyrows(values, expected):
    actual = ndvi_value(*values)
    if np.isnan(expected):
        assert np.isnan(actual)
    else:
        assert actual == pytest.approx(expected)
