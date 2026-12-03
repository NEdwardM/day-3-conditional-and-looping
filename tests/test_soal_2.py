import pytest

from helpers import fail, last_number, run_program

FOLDER = "soal_2_sum_of_primes"

INVALID = "range not valid"


@pytest.mark.parametrize(
    "inputs",
    [
        (10, 0),
        (-1, 10),
        (-5, -1),
        (20, 10),
    ],
)
def test_range_not_valid(inputs):
    output = run_program(FOLDER, inputs)
    if INVALID not in output.lower():
        fail(inputs, output, f'"{INVALID}"')


@pytest.mark.parametrize(
    "inputs, expected",
    [
        ((0, 10), 17),
        ((10, 20), 60),
        ((1, 100), 1060),
        ((90, 100), 97),
        ((14, 16), 0),
        ((1, 1), 0),
        ((0, 0), 0),
        ((2, 2), 2),
        ((2, 3), 5),
        ((20, 50), 251),
        ((1, 2000), 277050),
    ],
)
def test_sum_of_primes(inputs, expected):
    output = run_program(FOLDER, inputs)
    value = last_number(output)
    if INVALID in output.lower() or value is None or value != expected:
        fail(inputs, output, expected)
