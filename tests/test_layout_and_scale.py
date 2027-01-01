"""Axis scales, shared axes and automatic spacing."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pytest
from matplotlib.axes import Axes
from matplotlib.transforms import Bbox

from matplotlib_utilities import (
    AxisScale,
    AxisSharing,
    GraphAxis,
    GraphLayout,
    GraphParameters,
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


def test_auto_layout_keeps_labels_and_colorbars_apart(tmp_path: Path) -> None:
    maker = MatplotGraphMaker(
        layout=GraphLayout.from_row_column(row=2, column=2),
        parameters=GraphParameters(
            figsize=(6.0, 4.0), dpi=100, is_auto_layout_enabled=True
        ),
    )
    boxes: list[list[Axes]] = []
    for number in range(4):
        mesh = maker.pcolormesh(z=np.arange(25.0).reshape(5, 5) * 1e3, index=number)
        colorbar = maker.set_colorbar(mappable=mesh, index=number)
        maker.set_title(title="title", index=number)
        maker.set_label(label="x", axis=GraphAxis.X, index=number)
        maker.set_label(label="y", axis=GraphAxis.Y, index=number)
        boxes.append([maker.access_subplot(index=number), colorbar.ax])
    save_path = tmp_path / "figure.png"
    maker.finalize(save_path=str(save_path), is_showing_result_enabled=False)
    assert save_path.is_file()
    extents: list[Bbox] = []
    for group in boxes:
        group_extents = [axes.get_tightbbox() for axes in group]
        extents.append(Bbox.union([box for box in group_extents if box is not None]))
    for number, extent in enumerate(extents):
        assert not any(extent.overlaps(other) for other in extents[number + 1 :])
