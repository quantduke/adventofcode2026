"""Day 3 AoC 2026 solver."""

# from collections import Counter
from itertools import product  # , combinations
from scipy.spatial.distance import cdist
import numpy as np


class Solver3():
    """Provide solution to Day 3.

    Filename of text file to be passed as argument on initialisation.
    """

    def __init__(self, filename):
        # raw data
        self.data: np.array = np.array([])

        # map of tree locations (1 for tree, else 0)
        self.map: np.array = np.array([])

        # array of coordinates of trees in map
        self.tree_coords: np.array = np.array([])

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

        self.data = np.loadtxt(
            fname=filename,
            dtype='O',
            comments=None,
            ndmin=1)

        # ===== FORMATTING =====

        # initialise map array
        self.map = np.zeros(
            shape=(len(self.data), len(self.data[0])),
            dtype=int
            )

        # iterate through raw data to populate array
        for i, j in enumerate(self.data):
            # k is iterator over each row
            for k in enumerate(j):
                # represent each tree with 1, else 0
                self.map[i, k[0]] = 1 if k[1] == '#' else 0

        # ===== GENERATE TREE COORDINATES =====

        # initialise array of tree coordinates
        self.tree_coords = np.zeros(
            (np.count_nonzero(self.map), 2),  # 2 columns for x, y
            dtype=int)

        # populate coordinates
        # zip is for (x, y) arrays of trees in map
        for idx, coords in enumerate(zip(*self.map.nonzero())):
            self.tree_coords[idx, :] = coords

# =============================================================================
# ===== HELPERS =====
# =============================================================================

    def is_square(self, coord1: np.array, coord2: np.array) -> \
            (np.array, np.array):
        """Check if square is formed between two diagonal points.

        For given coordinates of two points postioned at opposite corners, \
        determine whether a square is formed.

        Can be used for single sets of coordinates, as well as a column array \
        of coordinates.
        """
        square_mask: np.array = np.subtract.reduce(
            np.abs(coord2 - coord1), axis=-1) == 0

        return coord1[square_mask], coord2[square_mask]

    def rotated_square_with_translation(
            self, coord1: np.array, coord2: np.array) -> \
            (np.array, np.array, np.array):
        """Check if [rotated] square is formed between two diagonal points, \
        and output the base translation between its corners.

        For given coordinates of two points postioned at top-left (TL) and \
        bottom-right (BR) corners, determine whether a square is formed, \
        allowing for rotated squares.

        Can be used for single sets of coordinates, as well as a column array \
        of coordinates.

        Logic with visual example:

        .#...
        ....#
        .....
        #....
        ...#.

        The translation from TL to BR is notated (i, j). This is the \
        composite of two similar translations: 1) TL to TR, and 2) TR to BR.

        This function seeks to:
          - check if each implied (i, j) is a true composite of two similar \
              translations, with a boolean output.
          - find the values of the translation of TL to TR, notated (x, y). \
              This can subsequently be used to form [rotated] squares.

        it can be shown that:
          i = (x + y)
          j = (y - x)
          therefore y = (i + j) / 2
          x = i - y
        """
        # ===== PROCESS COORDINATES =====

        # TL to BR translation
        i_j: np.array = coord2 - coord1

        # components of initial translation of TL to TR, (x, y)
        y: np.array = i_j.sum(axis=-1) / 2
        x: np.array = i_j[:, 0] - y

        # outputs
        square_mask: np.array = (y % 1) == 0
        corner_translation: np.array = np.array([x, y], dtype=int).T

        return (coord1[square_mask],
                coord2[square_mask],
                corner_translation[square_mask])

    def square_corners(self, coord1: np.array, coord2: np.array) -> np.array:
        """All four corner coordinates of one square formed between two \
        diagonal points.

        For given single coordinates of diagonals, return all coordinates \
        forming the corners of the square.

        Output coordinates take form: \
            top-left, top-right, bottom-right, bottom-left
        """
        # ===== WORKING VARIABLES =====

        # initialise output
        corners = np.array([])

        # ===== GENERATE CORNERS OF SQUARE =====

        # calculate corner coordinates. cartesian product of zipped arrays.
        corners = np.array(list(product(*zip(coord1, coord2))))

        # amend such that output coordinates are:
        # top-left, top-right, bottom-right, bottom-left
        corners[[-2, -1]] = corners[[-1, -2]]

        return corners

# =============================================================================
# ===== COUNT SQUARES FORMED BY TREES =====
# =============================================================================

    def tree_squares_count(self, tree_coords: np.array) -> int:
        """Calculate total number of squares formed by trees for a given set \
        of coordinates."""
        # ===== INITIALISE VARIABLES =====

        # total number of squares
        counter: int = 0

        # coordinate arrays
        top_left: np.array = np.array([])
        bottom_right: np.array = np.array([])

        # ===== TRAVERSE TREES =====

        # traverse tree coordinates
        for idx, coord in enumerate(tree_coords):

            # form array of candidate bottom right coordinates
            bottom_right = tree_coords[
                (tree_coords[:, 0] > coord[0]) &
                (tree_coords[:, 1] > coord[1])]

            # if no bottom right diagonals, next tree
            if not bottom_right.any():
                continue

            # match candidate array with top left coordinate
            top_left = tree_coords[[idx] * bottom_right.shape[0]]

            # find coordinate diagonals that form a square, and filter each \
            # coordinate array post-test

            top_left, bottom_right = self.is_square(top_left, bottom_right)

            # formulate full set of square coordinates
            for corners in map(self.square_corners, top_left, bottom_right):

                # check if all square coordinates wholly refer to trees
                if np.all(
                        (self.tree_coords == corners[:, None])
                        .all(axis=-1).any(axis=-1)):

                    # square of trees found, increment counter
                    counter += 1

        return counter

# =============================================================================
# ===== COUNT SQUARES FORMED BY TREES INCL. ROTATED SQUARES
# =============================================================================

    def tree_squares_and_rotated_count(self, tree_coords: np.array) -> int:
        """Calculate total number of squares, including rotated squares, \
        formed by trees for a given set of coordinates.

        Trees in the map are traversed, and candidate squares formulated.
        Squares are formed from the top-left (TL) apex, with rotations (θ) \
        about that point in th range: -45˚ > θ ≥ +45˚ clockwise.
        """
        # ===== INITIALISE VARIABLES =====

        # total number of squares
        counter: int = 0

        # coordinate arrays
        top_left: np.array = np.array([])
        top_right: np.array = np.array([])
        bottom_right: np.array = np.array([])
        bottom_left: np.array = np.array([])

        # corner translation array
        corner_translation: np.array = np.array([])

        # ===== TRAVERSE TREES =====

        # traverse tree coordinates
        for idx, coord in enumerate(tree_coords):

            # form array of candidate bottom right coordinates
            bottom_right = tree_coords[
                (tree_coords[:, 0] > coord[0]) &
                (tree_coords[:, 1] >= coord[1])]

            # if no bottom-right diagonals, next tree
            if not bottom_right.any():
                continue

            # match candidate array with top left coordinate
            top_left = tree_coords[[idx] * bottom_right.shape[0]]

            # find coordinate diagonals that form a square and filter each \
            # coordinate array post-test
            top_left, bottom_right, corner_translation = \
                self.rotated_square_with_translation(top_left, bottom_right)

            # formulate top-right and bottom-left coordinates
            top_right = top_left + corner_translation
            bottom_left = bottom_right - corner_translation

            # test for the presence of TR and BL in the tree map. Trivially, \
            # as TL and BR are the basis of the square formation, no test \
            # needed

            counter += bottom_right[
                (cdist(top_right, tree_coords) == 0).any(-1) &
                (cdist(bottom_left, tree_coords) == 0).any(-1)].shape[0]

        return counter

# =============================================================================
# ===== PART ONE SOLVE =====
# =============================================================================

    def solve_part_one(self) -> int:
        """Solve of Part 1.

        Return total squares formed by trees.
        """
        # Calculate total squares
        squares = self.tree_squares_count(tree_coords=self.tree_coords)

        self.solutions["Part One"] = squares

        # print and return
        print(f"Part One Solution:\t{self.solutions['Part One']}")

        return self.solutions["Part One"]

# =============================================================================
# ===== PART TWO SOLVE =====
# =============================================================================

    def solve_part_two(self) -> int:
        """Solve of Part 2.

        Return total [rotated] squares formed by trees.
        """
        # Calculate total squares
        squares = self.tree_squares_and_rotated_count(
            tree_coords=self.tree_coords)

        self.solutions["Part Two"] = squares

        # print and return
        print(f"Part Two Solution:\t{self.solutions['Part Two']}")

        return self.solutions["Part Two"]


if __name__ == '__main__':
    solver = Solver3('Input3.txt')

    # from time import perf_counter

    # start = perf_counter()
    solver.solve_part_one()
    # end = perf_counter()
    # print(f"{end-start}")

    # start = perf_counter()
    solver.solve_part_two()
    # end = perf_counter()
    # print(f"{end-start}")
