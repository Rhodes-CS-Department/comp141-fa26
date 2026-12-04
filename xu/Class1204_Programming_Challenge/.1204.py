"""Animated tests and progress tracking for the Friday practice session."""


from copy import deepcopy
from html import escape
from IPython.display import display, HTML



def short_value(value, limit=170):
    """Shorten long test values in the display while comparing full values."""
    value_text = repr(value)
    if len(value_text) > limit:
        half = (limit - 20) // 2
        return value_text[:half] + " ... " + value_text[-half:] + " (" + str(len(value_text)) + " characters)"
    return value_text

def show_tests(title, function, test_cases):
    rows = []
    passed_count = 0

    for number, (arguments, expected) in enumerate(test_cases, 1):
        original_arguments = deepcopy(arguments)
        given_arguments = deepcopy(arguments)

        try:
            actual = function(*given_arguments)
            unchanged = given_arguments == original_arguments
            passed = actual == expected and unchanged
            if not unchanged:
                detail = "The function changed an input value."
            else:
                detail = "Expected: " + short_value(expected) + " | Got: " + short_value(actual)
        except Exception as error:
            passed = False
            detail = type(error).__name__ + ": " + str(error)

        if passed:
            passed_count += 1
            symbol = "✓"
            status = "PASS"
            color = "#15803d"
        else:
            symbol = "✗"
            status = "FAIL"
            color = "#b91c1c"

        delay = (number - 1) * 0.12
        rows.append(
            "<div class='test-row' style='animation-delay:" + str(delay) + "s'>"
            "<span class='test-symbol' style='color:" + color + "'>" + symbol + "</span>"
            "<strong>Test " + str(number) + ": " + status + "</strong>"
            "<code>" + escape(short_value(arguments)) + "</code>"
            "<span class='test-detail'>" + escape(detail) + "</span></div>"
        )

    style = """
    <style>
      @keyframes revealTest {
        0% { opacity: 0; transform: translateY(10px) scale(.97); }
        75% { opacity: 1; transform: translateY(-2px) scale(1.01); }
        100% { opacity: 1; transform: translateY(0) scale(1); }
      }
      .test-panel { font-family: system-ui, sans-serif; border: 1px solid #cbd5e1;
        border-radius: 14px; padding: 14px 18px; margin: 8px 0; background: #f8fafc; }
      .test-panel h3 { margin: 0 0 10px 0; }
      .test-row { display: grid; grid-template-columns: 28px 100px minmax(100px, 1fr) minmax(150px, 2fr);
        gap: 8px; align-items: center; padding: 7px 9px; margin: 5px 0;
        border-radius: 9px; background: white; animation: revealTest .38s ease both; }
      .test-symbol { font-size: 22px; font-weight: 800; }
      .test-row code { overflow-wrap: anywhere; color: #334155; }
      .test-detail { color: #475569; overflow-wrap: anywhere; }
      @media (max-width: 700px) {
        .test-row { grid-template-columns: 28px 1fr; }
        .test-row code, .test-detail { grid-column: 2; }
      }
    </style>
    """
    heading = "<h3>" + escape(title) + " | " + str(passed_count) + "/" + str(len(test_cases)) + " tests passed</h3>"
    display(HTML(style + "<div class='test-panel'>" + heading + "".join(rows) + "</div>"))
    return passed_count == len(test_cases)

TEST_CASES = {'Challenge 1: Multiples of Three': [(([],), 0), (([1, 2, 4],), 0), (([3],), 1), (([4],), 0), (([0],), 1), (([-6, -3, 0, 2, 3, 6],), 5), (([3, 3, 3],), 3), (([-10, -9, -8, -6],), 2), (([-50, -49, -48, -47, -46, -45, -44, -43, -42, -41, -40, -39, -38, -37, -36, -35, -34, -33, -32, -31, -30, -29, -28, -27, -26, -25, -24, -23, -22, -21, -20, -19, -18, -17, -16, -15, -14, -13, -12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50],), 33), (([999999999999, -999999999999, 7],), 2)], 'Challenge 2: Count Vowels': [(('',), 0), (('Rhodes College',), 5), (('AEIOUaeiou',), 10), (('bcdfghjklm',), 0), (('y Y?',), 0), (('a a!',), 2), (('123!?',), 0), (('Umbrella',), 3), (('Line one\nLine two',), 7), (('AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb',), 1000)], 'Challenge 3: Keep the Even Numbers': [(([],), []), (([1, 3, 5],), []), (([2, 4, 6],), [2, 4, 6]), (([0, -2, 4, -3],), [0, -2, 4]), (([2, 2, 3, 2],), [2, 2, 2]), (([1],), []), (([-8],), [-8]), (([-5, -4, -3, -2, -1, 0, 1, 2],), [-4, -2, 0, 2]), (([7, 4, 3, 8, 2, 9],), [4, 8, 2]), (([-20, -19, -18, -17, -16, -15, -14, -13, -12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20],), [-20, -18, -16, -14, -12, -10, -8, -6, -4, -2, 0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20])], 'Challenge 4: Longest Streak': [(([],), 0), (([8],), 1), (([1, 2, 3],), 1), (([5, 5, 5, 5],), 4), (([1, 1, 2, 2],), 2), (([2, 2, 1, 1, 1, 3],), 3), (([-1, -1, -1],), 3), (([3, 3, 2, 2, 2, 3, 3, 3, 3],), 4), (([1, 2, 1, 2, 1],), 1), (([0, 0, -1, -1, -1, 0, 0],), 3)], 'Challenge 5: Sum Each Row': [(([],), []), (([[]],), [0]), (([[], [], []],), [0, 0, 0]), (([[5]],), [5]), (([[1, 2, 3], [4, 5, 6]],), [6, 15]), (([[5, -2, 0], [-1, -1, -1]],), [3, -3]), (([[1], [2], [3]],), [1, 2, 3]), (([[1, 2], [], [3]],), [3, 0, 3]), (([[1000000000000000000000000000000, -1000000000000000000000000000000], [999999999999]],), [0, 999999999999]), (([[1, 2, 3, 4, 5]],), [15])], 'Challenge 6: Count Local Peaks': [(([],), 0), (([[]],), 0), (([[7]],), 1), (([[1, 3, 2]],), 1), (([[1], [4], [2]],), 1), (([[4, 4], [4, 4]],), 0), (([[1, 4, 2], [7, 3, 9], [6, 2, 1]],), 3), (([[9, 1, 9], [1, 8, 1], [9, 1, 9]],), 5), (([[5, 5, 1], [5, 0, 5]],), 1), (([[0, -1, -2], [-1, -5, -1], [-2, -1, 0]],), 2)], 'Challenge 7: Neighbor Sums': [(([],), []), (([[]],), [[]]), (([[7]],), [[0]]), (([[1, 2, 3]],), [[2, 4, 2]]), (([[1], [2], [3]],), [[2], [4], [2]]), (([[1, 2], [3, 4]],), [[5, 5], [5, 5]]), (([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), [[6, 9, 8], [13, 20, 17], [12, 21, 14]]), (([[-1, 2], [3, -4]],), [[5, -5], [-5, 5]]), (([[0, 0, 0], [0, 0, 0]],), [[0, 0, 0], [0, 0, 0]]), (([[1, 2, 3, 4, 5]],), [[2, 4, 6, 8, 4]])]}

# Long inputs make it practical to catch mistakes that small examples miss.
large_numbers = list(range(1, 5001))
long_vowel_text = "aB3!e" * 1000
large_even_numbers = list(range(-2500, 2500))
long_streak_numbers = [7] * 2500 + list(range(2500))
large_sum_grid = [[row * 50 + column for column in range(50)] for row in range(50)]
large_checkerboard = [[int((row + column) % 2 == 0) for column in range(50)] for row in range(50)]
large_ones_grid = [[1 for column in range(50)] for row in range(50)]
large_ones_neighbors = [
    [int(row > 0) + int(row < 49) + int(column > 0) + int(column < 49)
     for column in range(50)]
    for row in range(50)
]

TEST_CASES["Challenge 1: Multiples of Three"].extend([
    (([0, 0, 0, 0, 0],), 5),
    (([2, 3, 4, 5, 6, 7],), 2),
    (([-3, -2, -1],), 1),
    (([9, -9, 18],), 3),
    ((large_numbers,), 1666),
])
TEST_CASES["Challenge 2: Count Vowels"].extend([
    (("Y" * 100,), 0),
    (("aeiou" * 20,), 100),
    (("café",), 1),
    (("AbCdE!",), 2),
    ((long_vowel_text,), 2000),
])
TEST_CASES["Challenge 3: Keep the Even Numbers"].extend([
    (([0, 0, 1, -1],), [0, 0]),
    (([-1, -3, -5],), []),
    (([2, 2, 2, 2],), [2, 2, 2, 2]),
    (([11, 12, 13, 14, 15],), [12, 14]),
    ((large_even_numbers,), list(range(-2500, 2500, 2))),
])
TEST_CASES["Challenge 4: Longest Streak"].extend([
    (([1, 1, 2, 2],), 2),
    (([4, 5, 5, 5],), 3),
    (([9, 9, 8, 8, 9, 9],), 2),
    (([1, 1, 1, 2, 2, 2],), 3),
    ((long_streak_numbers,), 2500),
])
TEST_CASES["Challenge 5: Sum Each Row"].extend([
    (([[], [0], [], [1, -1]],), [0, 0, 0, 0]),
    (([[10**50, -(10**50), 1], []],), [1, 0]),
    (([[-3, -3], [-2, -2]],), [-6, -4]),
    (([[9, 8, 7, 6, 5]],), [35]),
    ((large_sum_grid,), [sum(row) for row in large_sum_grid]),
])
TEST_CASES["Challenge 6: Count Local Peaks"].extend([
    ((large_checkerboard,), 1250),
    (([[1, 1, 1]],), 0),
    (([[2], [2], [1]],), 0),
    (([[0, -1], [-1, 0]],), 2),
    (([[0, 1, 1, 1, 0]],), 0),
])
TEST_CASES["Challenge 7: Neighbor Sums"].extend([
    (([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]],), [[8, 11, 14, 17, 14], [8, 16, 19, 22, 14]]),
    ((([[-1, -2], [-3, -4]]),), [[-5, -5], [-5, -5]]),
    (([[1], [2], [3], [4]],), [[2], [4], [6], [3]]),
    (([[0, 2, 0], [0, 0, 0]],), [[2, 0, 2], [0, 2, 0]]),
    ((large_ones_grid,), large_ones_neighbors),
])



solved_status = {}

def show_practice_progress():
    score = sum(1 for solved in solved_status.values() if solved)
    if score == 7:
        award = "Ace sticker and +4 final exam points"
    elif score >= 5:
        award = "Gold sticker and +2 final exam points"
    elif score >= 3:
        award = "Silver sticker and +1 final exam point"
    elif score >= 1:
        award = "Bronze sticker"
    else:
        award = "Keep going to earn a sticker"

    card = (
        "<div style='font-family:system-ui,sans-serif;border-radius:12px;padding:12px 16px;"
        "background:#f1f5f9;border-left:7px solid #2563eb;margin:8px 0'>"
        "<strong>Contest challenges fully solved: " + str(score) + "/7</strong><br>"
        + award + ". A challenge counts when all its tests pass.</div>"
    )
    display(HTML(card))


def check_problem(name, function):
    if name not in TEST_CASES:
        raise KeyError("Unknown challenge: " + name)
    solved_status[name] = show_tests(name, function, TEST_CASES[name])
    show_practice_progress()
    return solved_status[name]
