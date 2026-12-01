"""Animated checks for the Wednesday peak-index example."""

from copy import deepcopy
from html import escape
from IPython.display import display, HTML

PEAK_INDEX_CASES = [
    (([],), []),
    (([7],), []),
    (([1, 2],), []),
    (([1, 3, 2],), [1]),
    (([3, 2, 1],), []),
    (([1, 2, 3],), []),
    (([1, 3, 2, 5, 4, 0, 6, 5],), [1, 3, 6]),
    (([5, 5, 5],), []),
    (([5, 4, 5],), []),
    (([0, -1, 0],), []),
    (([-2, -1, -3],), [1]),
    (([1, 4, 3, 4, 1],), [1, 3]),
]


def short_value(value, limit=150):
    """Keep long test values readable in the result display."""
    value_text = repr(value)
    if len(value_text) > limit:
        half = (limit - 20) // 2
        return value_text[:half] + " ... " + value_text[-half:] + " (" + str(len(value_text)) + " characters)"
    return value_text


def check_peak_indexes(function):
    """Run every example and display one animated pass or fail row per case."""
    rows = []
    passed_count = 0

    for number, (arguments, expected) in enumerate(PEAK_INDEX_CASES, 1):
        try:
            actual = function(*deepcopy(arguments))
            passed = actual == expected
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
            "<span style='color:" + color + "'>" + symbol + "</span> "
            "<strong>Test " + str(number) + ": " + status + "</strong> "
            "<code>" + escape(short_value(arguments)) + "</code> "
            "<span>" + escape(detail) + "</span></div>"
        )

    style = """
    <style>
      @keyframes revealTest { 0% { opacity: 0; transform: translateY(8px); }
        100% { opacity: 1; transform: translateY(0); } }
      .test-panel { font-family: system-ui,sans-serif; border: 1px solid #cbd5e1;
        border-radius: 12px; padding: 14px 18px; background: #f8fafc; }
      .test-row { display: grid; grid-template-columns: 26px 110px minmax(100px,1fr) minmax(160px,2fr);
        gap: 8px; align-items: center; padding: 7px; margin: 5px 0; background: white;
        border-radius: 8px; animation: revealTest .35s ease both; }
      .test-row span:first-child { font-size: 20px; font-weight: 800; }
      .test-row code, .test-row span { overflow-wrap: anywhere; }
    </style>
    """
    heading = "<h3>Peak indexes | " + str(passed_count) + "/" + str(len(PEAK_INDEX_CASES)) + " tests passed</h3>"
    display(HTML(style + "<div class='test-panel'>" + heading + "".join(rows) + "</div>"))
    return passed_count == len(PEAK_INDEX_CASES)
