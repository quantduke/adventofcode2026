"""Day 4 AoC 2026 solver."""

import numpy as np


class Solver4():
    """Provide solution to Day 4.

    Filename of text file to be passed as argument on initialisation.
    """

    def __init__(self, filename):
        # raw data
        self.data: np.array = np.array([])
        self.data_concat: np.array = np.array([])

        # indexed instructions
        self.instr_idx: dict = {
            instr: idx for idx, instr in enumerate('?roygbv')}

        # barcodes
        self.barcodes: list(np.array) = []
        self.long_barcode: np.array = np.array([])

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
            fname=filename, dtype='O', ndmin=1)

        # remove delimiters by joining strings
        self.data_concat = np.array(''.join(self.data), dtype='O', ndmin=1)

        # ===== BARCODE ARRAYS =====

        # generate list of barcode arrays
        self.barcodes = [
            np.fromiter(map(lambda inx: self.instr_idx[inx], barcode), int)
            for barcode in self.data]

        # generate long barcode array
        self.long_barcode = np.fromiter(
            map(lambda inx: self.instr_idx[inx], self.data_concat[0]), int)

# =============================================================================
# ===== HELPER =====
# =============================================================================

    def shortest_sequence(self, barcode: np.array) -> int:
        """Calculate the shortest sequence of instructions needed to \
        replicate barcode, when repeated."""
        # ===== INITIALISE VARIABLES =====

        # indices of legible instructions
        non_zero_idx: np.array = barcode.nonzero()[0]

        # unique instructions
        unique_inx: np.array = np.unique_values(barcode[non_zero_idx])

        # working sub array for analysis
        sub_array: np.array = np.array([])

        # indices of legible instructions
        non_zero_sub: np.array = np.array([])

        # record compatibility of each instruction s
        sequence_check: np.array = np.array([])

        # ===== CASE 1: ALL ILLEGIBLE INSTRUCTIONS =====

        if non_zero_idx.shape[0] == 0:
            return 1

        # ===== CASE 2: ONE SINGLE INSTRUCTIONS =====

        if non_zero_idx.shape[0] == 1:
            return 1

        # ===== CASE 3: ONE TYPE OF INSTRUCTION (MULTIPLE INSTANCES) =====

        if (barcode[non_zero_idx] == barcode[non_zero_idx][0]).all():
            return 1

        # ===== CASE 4: SUB-SEQUENCE OF INSTRUCTIONS ====

        # traverse possible lengths of instruction sequences: values between \
        # number of unique instructions and full length of barcode
        for inx_length in range(unique_inx.size, barcode.size):

            # initialise array to check compliance for each instruction in \
            # sequence
            sequence_check = np.array([0] * inx_length)

            # traverse each instruction in sequence
            for inx_index in range(inx_length):

                # sub-array of barcode where instruction in sequence lands, \
                # if repeated
                sub_array = barcode[inx_index::inx_length]

                # mask removing illegible instructions
                non_zero_sub = sub_array.nonzero()[0]

                # check if repeating instruction is incompatible in barcode
                if np.unique_values(sub_array[non_zero_sub]).size > 1:

                    # if so, move to next sub-sequence length (early stop)
                    break

                # instruction compatible
                sequence_check[inx_index] = 1

            # check all instructions in sub-sequence compatible with barcode
            if sequence_check.all():
                return inx_length

        # ===== CASE 5: NO SUB-SEQUENCE OF INSTRUCTIONS FOUND =====

        return barcode.size

# =============================================================================
# ===== PART ONE SOLVE =====
# =============================================================================

    def solve_part_one(self) -> int:
        """Solve of Part 1.

        Return minimum total number of instructions.
        """
        # Calculate minimum total number of instructions
        self.solutions["Part One"] = sum(
            i for i in map(self.shortest_sequence, self.barcodes))

        # print and return
        print(f"Part One Solution:\t{self.solutions['Part One']}")

        return self.solutions["Part One"]

# =============================================================================
# ===== PART TWO SOLVE =====
# =============================================================================

    def solve_part_two(self) -> int:
        """Solve of Part 2.

        Return minimum total number of instructions.
        """
        # Calculate minimum total number of instructions
        self.solutions["Part Two"] = self.shortest_sequence(
            barcode=self.long_barcode)

        # print and return
        print(f"Part Two Solution:\t{self.solutions['Part Two']}")

        return self.solutions["Part Two"]


if __name__ == '__main__':
    solver = Solver4('Input4.txt')

    # from time import perf_counter

    # start = perf_counter()
    solver.solve_part_one()
    # end = perf_counter()
    # print(f"{end-start}")

    # start = perf_counter()
    solver.solve_part_two()
    # end = perf_counter()
    # print(f"{end-start}")
