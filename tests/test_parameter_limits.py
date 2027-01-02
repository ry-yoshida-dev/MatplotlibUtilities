"""The last accepted and the first rejected value of every bounded parameter."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from matplotlib_utilities import (
    AnnotateParameters,
    ArrowParameters,
    ArrowProperties,
    BarhParameters,
    BarParameters,
    BoxplotParameters,
    ColorbarExtend,
    ColorbarParameters,
    ContourParameters,
    ErrorbarParameters,
    FillBetweenParameters,
    GraphParameters,
    HexbinParameters,
    Hist2dParameters,
    HistParameters,
    ImscatterParameters,
    ImshowParameters,
    PieParameters,
    PlotParameters,
    QuiverParameters,
    RowColumnIndex,
    ScatterParameters,
    StreamplotParameters,
    ViolinplotParameters,
)

type Limit = tuple[Callable[..., object], str, object, object]

LIMITS: list[Limit] = [
    (AnnotateParameters, "fontsize", 0.1, 0.0),
    (AnnotateParameters, "fontweight", 0, -1),
    (AnnotateParameters, "fontweight", 1000, 1001),
    (ArrowParameters, "width", 0.1, 0.0),
    (ArrowParameters, "head_width", 0.1, 0.0),
    (ArrowParameters, "head_length", 0.1, 0.0),
    (ArrowParameters, "zorder", 0.0, -0.1),
    (ArrowProperties, "linewidth", 0.0, -0.1),
    (ArrowProperties, "shrinkA", 0.0, -0.1),
    (ArrowProperties, "shrinkB", 0.0, -0.1),
    (ArrowProperties, "alpha", 0.0, -0.1),
    (ArrowProperties, "alpha", 1.0, 1.1),
    (BarParameters, "width", 0.1, 0.0),
    (BarhParameters, "height", 0.1, 0.0),
    (BoxplotParameters, "whis", 0.0, -0.1),
    (BoxplotParameters, "whis", (0.0, 100.0), (0.0, 100.1)),
    (BoxplotParameters, "whis", (49.0, 50.0), (50.0, 50.0)),
    (BoxplotParameters, "widths", 0.1, 0.0),
    (BoxplotParameters, "widths", [0.1, 0.2], [0.1, 0.0]),
    (BoxplotParameters, "zorder", 0.0, -0.1),
    (ColorbarParameters, "fraction", 1.0, 1.1),
    (ColorbarParameters, "fraction", 0.1, 0.0),
    (ColorbarParameters, "pad", 1.0, 1.1),
    (ColorbarParameters, "pad", 0.0, -0.1),
    (ContourParameters, "levels", 1, 0),
    (ContourParameters, "levels", [0.0, 0.1], [0.1, 0.1]),
    (ContourParameters, "linewidths", 0.1, 0.0),
    (ErrorbarParameters, "capsize", 0.0, -0.1),
    (ErrorbarParameters, "errorevery", 1, 0),
    (FillBetweenParameters, "linewidth", 0.0, -0.1),
    (GraphParameters, "font_size", 0.1, 0.0),
    (GraphParameters, "w_space", 0.0, -0.1),
    (GraphParameters, "h_space", 0.0, -0.1),
    (GraphParameters, "dpi", 1, 0),
    (GraphParameters, "figsize", (0.1, 0.1), (0.0, 0.1)),
    (GraphParameters, "figsize", (0.1, 0.1), (0.1, 0.0)),
    (HexbinParameters, "gridsize", 1, 0),
    (HexbinParameters, "gridsize", (1, 1), (0, 1)),
    (HexbinParameters, "gridsize", (1, 1), (1, 0)),
    (HexbinParameters, "mincnt", 0, -1),
    (HexbinParameters, "extent", (0.0, 1.0, 0.0, 1.0), (1.0, 1.0, 0.0, 1.0)),
    (HexbinParameters, "extent", (0.0, 1.0, 0.0, 1.0), (0.0, 1.0, 1.0, 1.0)),
    (HexbinParameters, "linewidths", 0.0, -0.1),
    (Hist2dParameters, "bins", 1, 0),
    (Hist2dParameters, "bins", (1, 1), (0, 1)),
    (Hist2dParameters, "bins", (1, 1), (1, 0)),
    (HistParameters, "bins", 1, 0),
    (HistParameters, "bins", [0.0, 1.0], [0.0]),
    (HistParameters, "range", (0.0, 0.1), (0.1, 0.1)),
    (HistParameters, "rwidth", 1.0, 1.1),
    (HistParameters, "rwidth", 0.1, 0.0),
    (HistParameters, "linewidth", 0.0, -0.1),
    (ImscatterParameters, "zoom", 0.1, 0.0),
    (ImscatterParameters, "zorder", 0.0, -0.1),
    (ImshowParameters, "filterrad", 0.1, 0.0),
    (PieParameters, "pctdistance", 0.0, -0.1),
    (PieParameters, "labeldistance", 0.0, -0.1),
    (PlotParameters, "linewidth", 0.1, 0.0),
    (PlotParameters, "markersize", 0.1, 0.0),
    (PlotParameters, "markeredgewidth", 0.1, 0.0),
    (QuiverParameters, "scale", 0.1, 0.0),
    (QuiverParameters, "width", 0.1, 0.0),
    (QuiverParameters, "headwidth", 0.1, 0.0),
    (QuiverParameters, "headlength", 0.1, 0.0),
    (QuiverParameters, "headaxislength", 0.1, 0.0),
    (QuiverParameters, "minshaft", 1.0, 0.9),
    (QuiverParameters, "minlength", 1.0, 0.9),
    (ScatterParameters, "s", 0.0, -0.1),
    (StreamplotParameters, "density", 0.1, 0.0),
    (StreamplotParameters, "density", (0.1, 0.1), (0.0, 0.1)),
    (StreamplotParameters, "density", (0.1, 0.1), (0.1, 0.0)),
    (StreamplotParameters, "zorder", 0.0, -0.1),
    (ViolinplotParameters, "points", 2, 1),
    (ViolinplotParameters, "bw_method", 0.1, 0.0),
    (ViolinplotParameters, "widths", 0.1, 0.0),
    (ViolinplotParameters, "widths", [0.1, 0.2], [0.1, 0.0]),
]


@pytest.mark.parametrize(
    ("parameters", "name", "accepted", "rejected"),
    LIMITS,
    ids=[
        f"{parameters.__name__}-{name}-{rejected}"
        for parameters, name, _, rejected in LIMITS
    ],
)
def test_a_value_is_accepted_up_to_its_limit(
    parameters: Callable[..., object], name: str, accepted: object, rejected: object
) -> None:
    assert getattr(parameters(**{name: accepted}), name) == accepted
    with pytest.raises(ValueError, match=name):
        _ = parameters(**{name: rejected})


def test_color_limits_must_be_finite_and_ordered() -> None:
    assert ScatterParameters(vmin=1.0, vmax=1.0).vmax == 1.0
    with pytest.raises(ValueError, match="vmin must be less than or equal"):
        _ = ScatterParameters(vmin=1.1, vmax=1.0)
    with pytest.raises(ValueError, match="vmin must be finite"):
        _ = ScatterParameters(vmin=float("-inf"), vmax=1.0)
    with pytest.raises(ValueError, match="vmax must be finite"):
        _ = ScatterParameters(vmin=0.0, vmax=float("nan"))


def test_colorbar_options_must_fit_together() -> None:
    boundaries = ColorbarParameters(boundaries=[0.0, 1.0, 2.0], values=[0.5, 1.5])
    assert boundaries.values == [0.5, 1.5]
    with pytest.raises(ValueError, match="length 1 greater than values"):
        _ = ColorbarParameters(boundaries=[0.0, 1.0], values=[0.5, 1.5])
    assert ColorbarParameters(extend=ColorbarExtend.MAX, extendrect=True).extendrect
    with pytest.raises(ValueError, match="extendrect"):
        _ = ColorbarParameters(extendrect=True)


@pytest.mark.parametrize(("row", "column"), [(-1, 0), (0, -1)])
def test_a_subplot_index_must_not_be_negative(row: int, column: int) -> None:
    assert RowColumnIndex(row_index=0, column_index=0).tuple == (0, 0)
    with pytest.raises(ValueError, match="greater than or equal to 0"):
        _ = RowColumnIndex(row_index=row, column_index=column)
