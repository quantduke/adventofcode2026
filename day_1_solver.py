"""Day 1 AoC 2026 solver."""

from collections import Counter
import numpy as np


class Solver1():
    """Provide solution to Day 1.

    Filename of text file to be passed as argument on initialisation.
    """

    def __init__(self, filename):
        # raw data
        self.data: np.array = np.array([])

        # solutions dict
        self.solutions: dict = {"Part One": 0, "Part Two": 0}

        # ===== PROCESS DATA =====

        # import data
        self.import_data(filename)

    def __call__(self):
        """Full solve."""
        self.solve_part_one()
        self.solve_part_two()

# =============================================================================
# ===== DATA IMPORT =====
# =============================================================================

    def import_data(self, filename: str):
        """Import supplied data from text file."""
        self.data = np.loadtxt(filename, dtype=int)

# =============================================================================
# ===== TOP THREE IDS =====
# =============================================================================

    def top_three_ids(self, id_list) -> np.array:
        """Return array of 3 most common IDs from id_list."""
        return np.fromiter(
            [ID for ID, count in Counter(id_list).most_common()[:3]], int)

# =============================================================================
# ===== BOTTOM THREE IDS =====
# =============================================================================

    def bottom_three_ids(self, id_list) -> np.array:
        """Return array of 3 least common IDs from id_list."""
        return np.fromiter(
            [ID for ID, count in Counter(id_list).most_common()[-3:]], int)

# =============================================================================
# ===== PART ONE SOLVE =====
# =============================================================================

    def solve_part_one(self) -> int:
        """Solve of Part 1.

        Return product of three most common IDs.
        """
        # Calculate top three IDs
        top_three = self.top_three_ids(id_list=self.data)

        # Product
        self.solutions["Part One"] = np.prod(top_three)

        # print and return
        print(f"Part One Solution:\t{self.solutions['Part One']}")

        return self.solutions["Part One"]

# =============================================================================
# ===== PART TWO SOLVE =====
# =============================================================================

    def solve_part_two(self) -> int:
        """Solve of Part 2.

        Return product of three least common IDs.
        """
        # Calculate bottom three IDs
        bottom_three = self.bottom_three_ids(id_list=self.data)

        # Product
        self.solutions["Part Two"] = np.prod(bottom_three)

        # print and return
        print(f"Part Two Solution:\t{self.solutions['Part Two']}")

        return self.solutions["Part Two"]


if __name__ == '__main__':
    solver = Solver1('Input1.txt')

    # from time import perf_counter

    # start = perf_counter()
    solver.solve_part_one()
    # end = perf_counter()
    # print(f"{end-start}")

    # start = perf_counter()
    solver.solve_part_two()
    # end = perf_counter()
    # print(f"{end-start}")
