"""Axis scales and shared axes."""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pytest
from matplotlib.axes import Axes

from matplotlib_utilities import (
    AxisScale,
    AxisSharing,
    GraphAxis,
    GraphLayout,
    MatplotGraphMaker,
    TableAxis,
)


def _is_x_labeled(axes: Axes) -> bool:
    return any(label.get_visible() for label in axes.get_xticklabels())


def _is_y_labeled(axes: Axes) -> bool:
    return any(label.get_visible() for label in axes.get_yticklabels())


@pytest.mark.parametrize("scale", list(AxisScale))
def test_set_scale_changes_only_the_given_axis(scale: AxisScale) -> None:
    maker = MatplotGraphMaker()
    maker.set_scale(scale=scale, axis=GraphAxis.Y)
    assert maker.ax[0][0].get_yscale() == scale.value
    assert maker.ax[0][0].get_xscale() == "linear"
    maker.set_scale(scale=scale, axis=GraphAxis.X)
    assert maker.ax[0][0].get_xscale() == scale.value
    plt.close(maker.fig)


@pytest.mark.parametrize(
    ("sharing", "expected_numbers"),
    [
        (AxisSharing.NONE, {0}),
        (AxisSharing.ROW, {0, 1}),
        (AxisSharing.COLUMN, {0, 2}),
        (AxisSharing.ALL, {0, 1, 2, 3}),
    ],
)
def test_sharing_propagates_limits_within_the_group(
    sharing: AxisSharing, expected_numbers: set[int]
) -> None:
    maker = MatplotGraphMaker(
        layout=GraphLayout.from_row_column(
            row=2, column=2, x_sharing=sharing, y_sharing=sharing
        )
    )
    maker.set_lim(lower=3.0, upper=7.0, axis=GraphAxis.X, index=0)
    maker.set_lim(lower=3.0, upper=7.0, axis=GraphAxis.Y, index=0)
    subplots = [maker.access_subplot(index=number) for number in range(4)]
    assert {
        number for number, axes in enumerate(subplots) if axes.get_xlim() == (3.0, 7.0)
    } == expected_numbers
    assert {
        number for number, axes in enumerate(subplots) if axes.get_ylim() == (3.0, 7.0)
    } == expected_numbers
    plt.close(maker.fig)


def test_shared_tick_labels_remain_above_an_unused_cell() -> None:
    maker = MatplotGraphMaker(
        layout=GraphLayout.from_number(
            number=5,
            axis=TableAxis.COLUMN,
            axis_value=3,
            x_sharing=AxisSharing.ALL,
            y_sharing=AxisSharing.ALL,
        )
    )
    subplots = [maker.access_subplot(index=number) for number in range(5)]
    assert [_is_x_labeled(axes) for axes in subplots] == [
        False,
        False,
        True,
        True,
        True,
    ]
    assert [_is_y_labeled(axes) for axes in subplots] == [
        True,
        False,
        False,
        True,
        False,
    ]
    plt.close(maker.fig)


def test_tick_labels_stay_when_neighbors_do_not_share_the_axis() -> None:
    maker = MatplotGraphMaker(
        layout=GraphLayout.from_row_column(
            row=2, column=2, x_sharing=AxisSharing.ROW, y_sharing=AxisSharing.COLUMN
        )
    )
    for row in maker.ax:
        for axes in row:
            assert _is_x_labeled(axes)
            assert _is_y_labeled(axes)
    plt.close(maker.fig)
