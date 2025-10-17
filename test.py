"""Utility helpers to generate the classic Korean multiplication table (gugudan)."""

from __future__ import annotations

import argparse
from typing import Iterable, List


def generate_gugudan(
    min_dan: int = 2,
    max_dan: int = 9,
    columns_per_block: int = 4,
) -> List[str]:
    """Return the gugudan multiplication table as formatted lines.

    Parameters
    ----------
    min_dan:
        The smallest dan (multiplicand) to include. Defaults to 2.
    max_dan:
        The largest dan (multiplicand) to include. Defaults to 9.
    columns_per_block:
        The number of dans to display side-by-side before inserting a
        separating blank line. Defaults to 4, yielding two blocks (2-5, 6-9).

    Returns
    -------
    list[str]
        Lines representing the multiplication table formatted so that entries
        line up in columns for readability.

    Raises
    ------
    ValueError
        If the provided range of dans is invalid or if *columns_per_block* is
        less than 1.
    """

    if min_dan > max_dan:
        raise ValueError("min_dan must be less than or equal to max_dan")
    if min_dan < 1 or max_dan < 1:
        raise ValueError("Dans must be positive integers")
    if columns_per_block < 1:
        raise ValueError("columns_per_block must be at least 1")

    dans = list(range(min_dan, max_dan + 1))
    if not dans:
        return []

    cell_width = max(len(_format_expression(dan, 9)) for dan in dans)

    lines: List[str] = []
    for block_start in range(0, len(dans), columns_per_block):
        block = dans[block_start : block_start + columns_per_block]
        lines.extend(_format_block(block, cell_width))
        if block_start + columns_per_block < len(dans):
            lines.append("")

    return lines


def _format_block(dans: Iterable[int], cell_width: int) -> List[str]:
    """Return formatted lines for a contiguous block of dans."""

    block_dans = list(dans)
    header = "   ".join(f"{dan}단".ljust(cell_width) for dan in block_dans)
    block_lines = [header]
    for multiplier in range(1, 10):
        line = "   ".join(
            _format_expression(dan, multiplier).ljust(cell_width) for dan in block_dans
        )
        block_lines.append(line)
    return block_lines


def _format_expression(dan: int, multiplier: int) -> str:
    """Return a single multiplication expression."""

    return f"{dan} x {multiplier} = {dan * multiplier}"


def _parse_args(args: Iterable[str] | None = None) -> argparse.Namespace:
    """Parse command line arguments for the CLI interface."""

    parser = argparse.ArgumentParser(description="Generate the gugudan table")
    parser.add_argument(
        "--min-dan",
        type=int,
        default=2,
        help="The smallest dan (multiplicand) to include (default: 2)",
    )
    parser.add_argument(
        "--max-dan",
        type=int,
        default=9,
        help="The largest dan (multiplicand) to include (default: 9)",
    )
    parser.add_argument(
        "--columns-per-block",
        type=int,
        default=4,
        help="Number of dans to display side-by-side before a blank line (default: 4)",
    )
    return parser.parse_args(args=args)


def main() -> None:
    """Entry point for printing the gugudan table."""

    options = _parse_args()
    for line in generate_gugudan(
        min_dan=options.min_dan,
        max_dan=options.max_dan,
        columns_per_block=options.columns_per_block,
    ):
        print(line)


if __name__ == "__main__":
    main()
