from enum import Enum


class AxisSharing(Enum):
    """
    Which subplots of a layout share the limits, ticks and scale of an axis.

    Attributes
    ----------
    NONE: str
        Every subplot has its own axis.
    ALL: str
        All subplots share one axis.
    ROW: str
        The subplots of each row share one axis.
    COLUMN: str
        The subplots of each column share one axis.
    """

    NONE = "none"
    ALL = "all"
    ROW = "row"
    COLUMN = "column"
