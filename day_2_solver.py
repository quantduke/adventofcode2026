"""Day 2 AoC 2026 solver."""

from collections import Counter
import numpy as np


class Solver2():
    """Provide solution to Day 2.

    Filename of text file to be passed as argument on initialisation.
    """

    def __init__(self, filename):
        # raw data
        self.data: np.array = np.array([])

        # indexed waypoint motif
        self.waypoints: dict = {
            wpnt: idx for idx, wpnt in enumerate('roygbv')}

        # indexed program
        self.program: np.array = np.array([])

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
        # ===== IMPORT RAW DATA =====

        self.data = np.loadtxt(fname=filename, dtype='O', ndmin=1)

        # ===== PROGRAM INDEXING =====

        # index program to integer array
        self.program = np.fromiter(
            [self.waypoints[i] for i in self.data[0]], int)

# =============================================================================
# ===== TOTAL DISTANCE TRAVELLED =====
# =============================================================================

    def total_distance(self, program: np.array, start_waypoint: str) -> int:
        """Calculate total distance travelled for a given program and \
            starting waypoint."""
        # ===== ERROR CHECKING =====

        if start_waypoint not in self.waypoints:
            return 0

        # ===== INITIALISE VARIABLES =====

        # total distance
        distance: int = 0

        # starting waypoint index
        current_index: int = self.waypoints[start_waypoint]

        # ===== TRAVERSE PROGRAM =====

        for idx in program:

            # distance logic
            distance += (idx - current_index) + \
                (len(self.waypoints) if idx <= current_index else 0)

            # update current index
            current_index = idx

        return distance

# =============================================================================
# ===== OPTIMAL DISTANCE TRAVELLED =====
# =============================================================================

    def optimal_distance(self, program: np.array, start_waypoint: str) -> int:
        """Calculate optimal distance travelled for a given program and \
            starting waypoint, allowing for rearrangement of the program."""
        # ===== ERROR CHECKING =====

        if start_waypoint not in self.waypoints:
            return 0

        # ===== INITIALISE VARIABLES =====

        # total distance
        distance: int = 0

        # starting waypoint index
        current_index: int = self.waypoints[start_waypoint]

        # best waypoint
        best_waypoint: int = current_index

        # counts of each waypoint in program
        waypoint_counts: dict = {
            x[0]: x[1] for x in Counter(program).most_common()}

        # find set difference between program waypoints and all possible \
        # waypoints, adding any missing elements as zero counts
        waypoint_counts = waypoint_counts | {}.fromkeys(
            np.setdiff1d(
                list(self.waypoints.values()), list(waypoint_counts.keys())),
            0)

        # ===== TRAVERSE PROGRAM WAYPOINTS =====

        # for idx in program:
        while sum(list(waypoint_counts.values())) != 0:

            # find best avaiable waypoint
            if waypoint_counts[best_waypoint] == 0:

                # decrement best choice to next best
                best_waypoint = (best_waypoint - 1) % len(self.waypoints)

                continue

            # distance logic
            distance += (best_waypoint - current_index) + \
                (len(self.waypoints) if best_waypoint <= current_index else 0)

            # one optimal waypoint used, decrement count
            waypoint_counts[best_waypoint] -= 1

            # update current index
            current_index = best_waypoint

        return distance

# =============================================================================
# ===== PART ONE SOLVE =====
# =============================================================================

    def solve_part_one(self) -> int:
        """Solve of Part 1.

        Return total distance travelled.
        """
        # Calculate total distance
        distance = self.total_distance(
            program=self.program, start_waypoint='r')

        self.solutions["Part One"] = distance

        # print and return
        print(f"Part One Solution:\t{self.solutions['Part One']}")

        return self.solutions["Part One"]

# =============================================================================
# ===== PART TWO SOLVE =====
# =============================================================================

    def solve_part_two(self) -> int:
        """Solve of Part 2.

        Return optimal distance travelled.
        """
        # Calculate optimal distance
        distance = self.optimal_distance(
            program=self.program, start_waypoint='r')

        self.solutions["Part Two"] = distance

        # print and return
        print(f"Part Two Solution:\t{self.solutions['Part Two']}")

        return self.solutions["Part Two"]


if __name__ == '__main__':
    solver = Solver2('Input2.txt')

    # from time import perf_counter

    # start = perf_counter()
    solver.solve_part_one()
    # end = perf_counter()
    # print(f"{end-start}")

    # start = perf_counter()
    solver.solve_part_two()
    # end = perf_counter()
    # print(f"{end-start}")
