import pytest

from helpers import fail, find_number, run_program

FOLDER = "soal_1_average_until_zero"


@pytest.mark.parametrize(
    "inputs, expected",
    [
        ([1, 2, 3, 0], 2),
        ([1, 2, 0], 1.5),
        ([5, 0], 5),
        ([-1, -3, 0], -2),
        ([10, 20, 30, 40, 0], 25),
        ([4, 0, 9, 0], 4),  # berhenti di 0 yang pertama
    ],
)
def test_average(inputs, expected):
    output = run_program(FOLDER, inputs)
    value = find_number("average", output)
    if value is None or value != pytest.approx(expected):
        fail(inputs, output, f"average = {expected}")


def test_no_data():
    output = run_program(FOLDER, [0])
    if "no data" not in output.lower():
        fail([0], output, "no data")
