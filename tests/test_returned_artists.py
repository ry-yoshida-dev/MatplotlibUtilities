# pyright: reportUnknownMemberType=false
"""Artists returned by the drawing methods, and what they can be passed to."""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pytest
from matplotlib.colors import LogNorm

from matplotlib_utilities import (
    ArrowParameters,
    LineParameters,
    MatplotGraphMaker,
    Orientation,
    PlotParameters,
    ScatterParameters,
)


def test_series_methods_return_what_they_drew() -> None:
    maker = MatplotGraphMaker()
    axes = maker.access_subplot(index=0)
    x = np.arange(3.0)
    y = np.array([1.0, 2.0, 3.0])
    lines = maker.plot(x=x, y=y, subparams=PlotParameters(label="line"))
    assert lines == list(axes.get_lines())
    assert len(maker.step(x=x, y=y)) == 1
    assert len(maker.bar(x=x, height=y).patches) == 3
    assert len(maker.barh(y=x, width=y).patches) == 3
    assert maker.errorbar(x=x, y=y, yerr=0.1).has_yerr
    assert maker.fill_between(x=x, y1=y) in axes.collections
    assert len(maker.stackplot(x=x, ys=[y, y])) == 2
    plt.close(maker.fig)


def test_bars_can_be_labeled_with_their_values() -> None:
    maker = MatplotGraphMaker()
    bars = maker.bar(x=np.arange(2.0), height=np.array([1.0, 2.0]))
    labels = maker.access_subplot(index=0).bar_label(bars)
    assert [label.get_text() for label in labels] == ["1", "2"]
    plt.close(maker.fig)


@pytest.mark.parametrize("overhang", [-0.5, 0.0, 0.5, 1.5])
def test_overhang_moves_the_back_of_the_arrow_head(overhang: float) -> None:
    maker = MatplotGraphMaker()
    arrow = maker.arrow(
        x=0.0,
        y=0.0,
        dx=1.0,
        dy=0.0,
        subparams=ArrowParameters(
            width=0.1, head_width=0.3, head_length=0.2, overhang=overhang
        ),
    )
    # The head spans 1.0 to 1.2; its back meets the shaft a part of its length further on.
    vertices = np.asarray(arrow.get_xy(), dtype=np.float64)
    is_junction = np.isclose(np.abs(vertices[:, 1]), 0.05) & (vertices[:, 0] > 0.5)
    np.testing.assert_allclose(vertices[is_junction, 0], 1.0 + 0.2 * overhang)
    assert np.count_nonzero(is_junction) >= 2
    plt.close(maker.fig)


def test_decorations_return_what_they_drew() -> None:
    maker = MatplotGraphMaker()
    axes = maker.access_subplot(index=0)
    for orientation in Orientation:
        line = maker.line(
            value=0.5, orientation=orientation, subparams=LineParameters(label="limit")
        )
        assert line in axes.get_lines()
        band = maker.span(start=0.1, end=0.2, orientation=orientation)
        assert band in axes.patches
    assert maker.annotate(text="here", xy=(0.0, 0.0)) in axes.texts
    assert maker.legend() is axes.get_legend()
    assert maker.arrow(x=0.0, y=0.0, dx=1.0, dy=1.0) in axes.patches
    plt.close(maker.fig)


def test_vector_fields_colored_by_value_accept_a_colorbar() -> None:
    maker = MatplotGraphMaker()
    x = np.arange(4.0)
    u = np.ones((4, 4))
    speed = np.arange(16.0).reshape(4, 4)
    arrows = maker.quiver(u=u, v=u, c=speed)
    assert maker.set_colorbar(mappable=arrows).mappable is arrows
    streamlines = maker.streamplot(x=x, y=x, u=u, v=u, color_values=speed)
    colorbar = maker.set_colorbar(mappable=streamlines.lines)
    assert colorbar.mappable is streamlines.lines
    plt.close(maker.fig)


def test_scatter_applies_the_given_norm() -> None:
    maker = MatplotGraphMaker()
    norm = LogNorm(vmin=1.0, vmax=100.0)
    x = np.arange(3.0)
    points = maker.scatter(
        x=x, y=x, subparams=ScatterParameters(c=np.array([1.0, 10.0, 100.0]), norm=norm)
    )
    assert points.norm is norm
    plt.close(maker.fig)


def test_scatter_rejects_norm_combined_with_limits() -> None:
    with pytest.raises(ValueError, match="norm cannot be combined"):
        _ = ScatterParameters(c=np.arange(3.0), norm=LogNorm(), vmin=1.0)
