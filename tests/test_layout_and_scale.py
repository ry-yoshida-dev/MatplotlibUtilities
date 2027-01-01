"""Axis scales."""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pytest

from matplotlib_utilities import AxisScale, GraphAxis, MatplotGraphMaker


@pytest.mark.parametrize("scale", list(AxisScale))
def test_set_scale_changes_only_the_given_axis(scale: AxisScale) -> None:
    maker = MatplotGraphMaker()
    maker.set_scale(scale=scale, axis=GraphAxis.Y)
    assert maker.ax[0][0].get_yscale() == scale.value
    assert maker.ax[0][0].get_xscale() == "linear"
    maker.set_scale(scale=scale, axis=GraphAxis.X)
    assert maker.ax[0][0].get_xscale() == scale.value
    plt.close(maker.fig)
