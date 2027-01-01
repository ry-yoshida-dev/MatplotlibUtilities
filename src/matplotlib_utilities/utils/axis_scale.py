from .keyword_enum import KeywordEnum


class AxisScale(KeywordEnum):
    """
    How data values are mapped to positions along an axis.

    Attributes
    ----------
    LINEAR: str
        Equal distances for equal differences.
    LOG: str
        Equal distances for equal ratios. Non-positive values cannot be shown.
    SYMLOG: str
        Logarithmic in both directions from zero and linear close to it, which
        suits data that spans magnitudes and also holds zero or negative values.
    LOGIT: str
        Stretches both ends of the open interval (0, 1), which suits
        probabilities close to 0 or 1.
    """

    LINEAR = "linear"
    LOG = "log"
    SYMLOG = "symlog"
    LOGIT = "logit"
