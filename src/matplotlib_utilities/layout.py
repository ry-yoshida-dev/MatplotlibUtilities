from __future__ import annotations

import math
from collections.abc import Iterator
from dataclasses import dataclass

from .utils import AxisSharing, TableAxis


@dataclass(frozen=True)
class GraphLayout:
    """
    A class for layouting the matplotlib graphs.

    Attributes
    ----------
    number: int
        The number of subplots.
    column: int
        The number of columns in the subplots.
    row: int
        The number of rows in the subplots.
    x_sharing: AxisSharing
        Which subplots share their x axis. Tick labels of a shared axis are
        drawn only on the lowest subplot of each column.
    y_sharing: AxisSharing
        Which subplots share their y axis. Tick labels of a shared axis are
        drawn only on the leftmost subplot of each row.
    """

    number: int
    column: int
    row: int
    x_sharing: AxisSharing = AxisSharing.NONE
    y_sharing: AxisSharing = AxisSharing.NONE

    def __post_init__(self) -> None:
        if self.number < 1:
            raise ValueError(f"number must be at least 1, got {self.number}")
        if self.column < 1:
            raise ValueError(f"column must be at least 1, got {self.column}")
        if self.row < 1:
            raise ValueError(f"row must be at least 1, got {self.row}")
        if self.number > self.column * self.row:
            raise ValueError(
                f"number must fit in the grid, got {self.number} for {self.row} rows of {self.column}"
            )

    def __iter__(self) -> Iterator[tuple[int, int]]:
        """
        Iterate over the layout.

        Returns
        -------
        Iterator[tuple[int, int]]:
            The iterator of the layout.
        """
        counter = 0
        for row in range(self.row):
            for column in range(self.column):
                counter += 1
                if counter > self.number:
                    break
                yield row, column

    def __len__(self) -> int:
        """
        Get the number of subplots.

        Returns
        -------
        int:
            The number of subplots.
        """
        return self.number

    @classmethod
    def from_number(
        cls,
        number: int,
        axis: TableAxis = TableAxis.COLUMN,
        axis_value: int = 1,
        x_sharing: AxisSharing = AxisSharing.NONE,
        y_sharing: AxisSharing = AxisSharing.NONE,
    ) -> GraphLayout:
        """
        Create a layout from the number and axis.

        Parameters
        ----------
        number: int
            The number of subplots.
        axis: TableAxis
            The axis to layout on.
        axis_value: int
            The number of columns or rows along the axis, at least 1.
        x_sharing: AxisSharing
            Which subplots share their x axis.
        y_sharing: AxisSharing
            Which subplots share their y axis.

        Returns
        -------
        Layout:
            The layout of matplotlib graphs.

        Raises
        ------
        ValueError
            If number or axis_value is below 1.
        """
        if axis_value < 1:
            raise ValueError(f"axis_value must be at least 1, got {axis_value}")
        other_axis_value = math.ceil(number / axis_value)
        match axis:
            case TableAxis.COLUMN:
                column, row = axis_value, other_axis_value
            case TableAxis.ROW:
                column, row = other_axis_value, axis_value
        return cls(
            number=number,
            column=column,
            row=row,
            x_sharing=x_sharing,
            y_sharing=y_sharing,
        )

    @classmethod
    def from_row_column(
        cls,
        row: int,
        column: int,
        x_sharing: AxisSharing = AxisSharing.NONE,
        y_sharing: AxisSharing = AxisSharing.NONE,
    ) -> GraphLayout:
        """
        Create a layout from the row and column.

        Parameters
        ----------
        row: int
            The number of rows in the subplots.
        column: int
            The number of columns in the subplots.
        x_sharing: AxisSharing
            Which subplots share their x axis.
        y_sharing: AxisSharing
            Which subplots share their y axis.

        Returns
        -------
        Layout:
            The layout of matplotlib graphs.
        """
        return cls(
            number=row * column,
            column=column,
            row=row,
            x_sharing=x_sharing,
            y_sharing=y_sharing,
        )

    def from_row_column_to_number(
        self,
        row_index: int,
        column_index: int,
    ) -> int:
        """
        Create a number from the row and column.

        Parameters
        ----------
        row_index: int
            The index of the row.
        column_index: int
            The index of the column.

        Returns
        -------
        int:
            The number of the subplot.
        """
        self._validate_row_column_index(row_index=row_index, column_index=column_index)
        number = row_index * self.column + column_index
        self._validate_number(number=number)
        return number

    def from_number_to_row_column_index(
        self,
        number: int,
    ) -> tuple[int, int]:
        """
        Create a row and column from the number.

        Parameters
        ----------
        number: int
            The number of the subplot.

        Returns
        -------
        tuple[int, int]:
            The row and column of the subplot.
        """
        self._validate_number(number=number)
        row = number // self.column
        column = number % self.column
        return row, column

    def _validate_number(self, number: int) -> None:
        """
        Validate the number.

        Parameters
        ----------
        number: int
            The number to validate.
        """
        if number < 0:
            raise ValueError(f"input number is out of range, got {number}")
        if number >= self.number:
            raise ValueError(f"input number is out of range, got {number}")

    def _validate_row_column_index(self, row_index: int, column_index: int) -> None:
        """
        Validate the row and column index.

        Parameters
        ----------
        row_index: int
            The index of the row.
        column_index: int
            The index of the column.
        """
        if row_index < 0:
            raise ValueError(f"row index is out of range, got {row_index}")
        if row_index >= self.row:
            raise ValueError(f"row index is out of range, got {row_index}")
        if column_index < 0:
            raise ValueError(f"column index is out of range, got {column_index}")
        if column_index >= self.column:
            raise ValueError(f"column index is out of range, got {column_index}")
