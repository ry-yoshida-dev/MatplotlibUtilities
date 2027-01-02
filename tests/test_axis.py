"""Labels, limits, direction, grid and ticks of one axis, leaving the other alone."""

from __future__ import annotations

from collections.abc import Iterator

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pytest

from matplotlib_utilities import (
    GraphAxis,
    GraphLayout,
    GridAxis,
    GridParameters,
    MatplotGraphMaker,
    RowColumnIndex,
    TableAxis,
    TickParamsParameters,
)


@pytest.fixture
def maker() -> Iterator[MatplotGraphMaker]:
    graph_maker = MatplotGraphMaker()
    yield graph_maker
    plt.close(graph_maker.fig)


@pytest.mark.parametrize("axis", list(GraphAxis))
def test_an_axis_method_changes_only_the_given_axis(
    axis: GraphAxis, maker: MatplotGraphMaker
) -> None:
    subplot = maker.access_subplot(index=0)
    maker.set_lim(lower=2.0, upper=8.0, axis=axis)
    maker.set_label(label="value", axis=axis)
    maker.set_ticks(positions=[3.0, 5.0], axis=axis, labels=["low", "high"])
    maker.invert(axis=axis)
    limits = {GraphAxis.X: subplot.get_xlim(), GraphAxis.Y: subplot.get_ylim()}
    labels = {GraphAxis.X: subplot.get_xlabel(), GraphAxis.Y: subplot.get_ylabel()}
    ticks = {
        GraphAxis.X: [tick.get_text() for tick in subplot.get_xticklabels()],
        GraphAxis.Y: [tick.get_text() for tick in subplot.get_yticklabels()],
    }
    assert limits == {axis: (8.0, 2.0), axis.other_axis: (0.0, 1.0)}
    assert labels == {axis: "value", axis.other_axis: ""}
    assert ticks[axis] == ["low", "high"]
    assert "low" not in ticks[axis.other_axis]


def test_tick_labels_must_match_the_positions(maker: MatplotGraphMaker) -> None:
    with pytest.raises(ValueError, match="one entry per position"):
        maker.set_ticks(positions=[1.0, 2.0], axis=GraphAxis.X, labels=["one"])


def test_the_grid_is_drawn_for_the_given_axis(maker: MatplotGraphMaker) -> None:
    maker.set_grid(subparams=GridParameters(axis=GridAxis.Y, alpha=0.5))
    subplot = maker.access_subplot(index=0)
    assert not any(line.get_visible() for line in subplot.get_xgridlines())
    assert all(line.get_visible() for line in subplot.get_ygridlines())
    assert {line.get_alpha() for line in subplot.get_ygridlines()} == {0.5}


def test_tick_labels_can_be_deleted(maker: MatplotGraphMaker) -> None:
    maker.delete_axis_label(subparams=TickParamsParameters(labelbottom=False))
    subplot = maker.access_subplot(index=0)
    assert not any(label.get_visible() for label in subplot.get_xticklabels())
    assert all(label.get_visible() for label in subplot.get_yticklabels())


def test_every_axis_enum_names_its_counterpart() -> None:
    assert GraphAxis.X.other_axis is GraphAxis.Y
    assert GraphAxis.Y.other_axis is GraphAxis.X
    assert TableAxis.ROW.other_axis is TableAxis.COLUMN
    assert TableAxis.COLUMN.other_axis is TableAxis.ROW


@pytest.mark.parametrize(("number", "row", "column"), [(0, 1, 1), (1, 0, 1), (1, 1, 0)])
def test_a_layout_needs_at_least_one_of_everything(
    number: int, row: int, column: int
) -> None:
    with pytest.raises(ValueError, match="must be at least 1"):
        _ = GraphLayout(number=number, column=column, row=row)


def test_layout_positions_round_trip_in_row_major_order() -> None:
    layout = GraphLayout(number=5, column=3, row=2)
    cells = list(layout)
    assert cells == [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1)]
    assert [layout.from_row_column_to_number(*cell) for cell in cells] == [
        *range(len(layout))
    ]
    assert [layout.from_number_to_row_column_index(n) for n in range(5)] == cells


@pytest.mark.parametrize("cell", [(-1, 0), (2, 0), (0, -1), (0, 3), (1, 2)])
def test_a_cell_without_a_subplot_is_rejected(cell: tuple[int, int]) -> None:
    layout = GraphLayout(number=5, column=3, row=2)
    with pytest.raises(ValueError, match="out of range"):
        _ = layout.from_row_column_to_number(*cell)


def test_a_number_outside_the_layout_is_rejected() -> None:
    layout = GraphLayout(number=5, column=3, row=2)
    for number in (-1, 5):
        with pytest.raises(ValueError, match="out of range"):
            _ = layout.from_number_to_row_column_index(number)


def test_subplots_are_found_by_row_and_column() -> None:
    maker = MatplotGraphMaker(layout=GraphLayout.from_row_column(row=2, column=3))
    index = maker.get_subplot_index_from_row_column(row_index=1, column_index=2)
    assert index == maker.get_subplot_index_from_number(5)
    assert index == RowColumnIndex(row_index=1, column_index=2)
    assert maker.access_subplot(index=index) is maker.ax[1][2]
    plt.close(maker.fig)
