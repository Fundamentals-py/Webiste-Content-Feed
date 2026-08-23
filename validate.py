import re
import sys
from pathlib import Path
from collections import Counter


# ============================================================
# CONFIGURATION
# ============================================================

REQUIRED_FIELDS = [
    "id",
    "title",
    "diff",
    "desc",
    "examples",
    "testCases",
    "hiddenCases",
    "tryOptions",
    "tryCorrect",
    "tryInput",
    "defaultCode",
    "runnerTemplate"
]

VALID_DIFFICULTIES = {"easy", "medium", "hard"}

# Language IDs used by your platform
LANGUAGES = {
    "54": "C++",
    "50": "C",
    "62": "Java",
    "71": "Python",
    "63": "JavaScript"
}

MIN_EXAMPLES = 2
MIN_TEST_CASES = 2
MIN_HIDDEN_CASES = 3
MIN_TRY_OPTIONS = 3

PLACEHOLDERS = [
    "TODO",
    "FIXME",
    "coming soon",
    "write your question here",
    "add description",
    "sample description"
]


# ============================================================
# RESULT OBJECT
# ============================================================

class ProblemResult:

    def __init__(self, problem_id):
        self.problem_id = problem_id
        self.errors = []
        self.warnings = []

    def error(self, message):
        self.errors.append(message)

    def warning(self, message):
        self.warnings.append(message)

    @property
    def passed(self):
        return len(self.errors) == 0


# ============================================================
# JAVASCRIPT PARSING HELPERS
# ============================================================

def extract_problems_block(text):
    """
    Extract:

        problems: [
            ...
        ]

    from the JavaScript file.

    Uses bracket matching rather than a simple regex because
    the problems contain nested objects and arrays.
    """

    match = re.search(r'\bproblems\s*:\s*\[', text)

    if not match:
        raise ValueError("Could not find 'problems: [' in the file.")

    start = match.end() - 1

    depth = 0
    quote = None
    escape = False

    for i in range(start, len(text)):

        char = text[i]

        if quote:

            if escape:
                escape = False
                continue

            if char == "\\":
                escape = True
                continue

            if char == quote:
                quote = None

            continue

        if char in ("'", '"', "`"):
            quote = char
            continue

        if char == "[":
            depth += 1

        elif char == "]":
            depth -= 1

            if depth == 0:
                return text[start:i + 1]

    raise ValueError("Could not find closing ] for problems array.")


def extract_problem_objects(problems_block):
    """
    Extract individual top-level { ... } objects from problems: [].
    """

    objects = []

    depth = 0
    start = None

    quote = None
    escape = False

    for i, char in enumerate(problems_block):

        if quote:

            if escape:
                escape = False
                continue

            if char == "\\":
                escape = True
                continue

            if char == quote:
                quote = None

            continue

        if char in ("'", '"', "`"):
            quote = char
            continue

        if char == "{":

            if depth == 0:
                start = i

            depth += 1

        elif char == "}":

            depth -= 1

            if depth == 0 and start is not None:
                objects.append(problems_block[start:i + 1])
                start = None

    return objects


def extract_field(object_text, field_name):
    """
    Extract the approximate value of a field.

    This validator intentionally does not execute the engineer's JS.
    """

    pattern = rf'\b{re.escape(field_name)}\s*:'

    match = re.search(pattern, object_text)

    if not match:
        return None

    start = match.end()

    while start < len(object_text) and object_text[start].isspace():
        start += 1

    if start >= len(object_text):
        return ""

    first = object_text[start]

    # String
    if first in ("'", '"', "`"):

        quote = first
        i = start + 1
        escape = False

        while i < len(object_text):

            if escape:
                escape = False

            elif object_text[i] == "\\":
                escape = True

            elif object_text[i] == quote:
                return object_text[start:i + 1]

            i += 1

        return object_text[start:]

    # Array / Object
    if first in "[{":

        opening = first
        closing = "]" if first == "[" else "}"

        depth = 0
        quote = None
        escape = False

        for i in range(start, len(object_text)):

            char = object_text[i]

            if quote:

                if escape:
                    escape = False
                    continue

                if char == "\\":
                    escape = True
                    continue

                if char == quote:
                    quote = None

                continue

            if char in ("'", '"', "`"):
                quote = char
                continue

            if char == opening:
                depth += 1

            elif char == closing:
                depth -= 1

                if depth == 0:
                    return object_text[start:i + 1]

        return object_text[start:]

    # Number / identifier / boolean
    match = re.match(
        r'([^\s,}\]]+)',
        object_text[start:]
    )

    if match:
        return match.group(1)

    return ""


def strip_quotes(value):
    if value is None:
        return None

    value = value.strip()

    if len(value) >= 2:
        if value[0] in ("'", '"', "`") and value[-1] == value[0]:
            return value[1:-1]

    return value


def count_array_objects(value):
    """
    Count objects like:

        [
            { ... },
            { ... }
        ]
    """

    if not value or not value.startswith("["):
        return 0

    return len(extract_problem_objects(value))


def extract_array_objects(value):
    if not value or not value.startswith("["):
        return []

    return extract_problem_objects(value)


# ============================================================
# GENERAL VALIDATION
# ============================================================

def validate_required_fields(problem_text, result):

    for field in REQUIRED_FIELDS:

        value = extract_field(problem_text, field)

        if value is None:
            result.error(f"Missing required field: {field}")

        elif not value.strip():
            result.error(f"Empty field: {field}")


def validate_basic_fields(problem_text, result):

    problem_id = strip_quotes(
        extract_field(problem_text, "id")
    )

    title = strip_quotes(
        extract_field(problem_text, "title")
    )

    diff = strip_quotes(
        extract_field(problem_text, "diff")
    )

    desc = strip_quotes(
        extract_field(problem_text, "desc")
    )

    if not problem_id:
        result.error("id is empty")

    if not title:
        result.error("title is empty")

    elif len(title) < 5:
        result.warning("title is very short")

    if diff not in VALID_DIFFICULTIES:
        result.error(
            f"Invalid diff '{diff}'. "
            f"Expected: easy, medium, hard"
        )

    if not desc:
        result.error("desc is empty")

    elif len(desc) < 20:
        result.warning(
            "description is very short"
        )


# ============================================================
# EXAMPLES
# ============================================================

def validate_examples(problem_text, result):

    value = extract_field(problem_text, "examples")

    if not value:
        return

    examples = extract_array_objects(value)

    if len(examples) < MIN_EXAMPLES:
        result.error(
            f"Minimum {MIN_EXAMPLES} examples required. "
            f"Found {len(examples)}."
        )

    seen = set()

    for index, example in enumerate(examples, 1):

        input_value = strip_quotes(
            extract_field(example, "in")
        )

        output_value = strip_quotes(
            extract_field(example, "out")
        )

        explanation = strip_quotes(
            extract_field(example, "exp")
        )

        if input_value is None:
            result.error(
                f"Example {index}: missing 'in'"
            )

        if output_value is None:
            result.error(
                f"Example {index}: missing 'out'"
            )

        if explanation is None:
            result.error(
                f"Example {index}: missing 'exp'"
            )

        key = (
            input_value,
            output_value
        )

        if key in seen:
            result.warning(
                f"Example {index}: duplicate example"
            )

        seen.add(key)


# ============================================================
# TEST CASES
# ============================================================

def validate_test_cases(problem_text, result):

    value = extract_field(problem_text, "testCases")

    if not value:
        return

    cases = extract_array_objects(value)

    if len(cases) < MIN_TEST_CASES:
        result.error(
            f"Minimum {MIN_TEST_CASES} testCases required. "
            f"Found {len(cases)}."
        )

    for index, case in enumerate(cases, 1):

        label = strip_quotes(
            extract_field(case, "label")
        )

        input_value = strip_quotes(
            extract_field(case, "value")
        )

        if label is None:
            result.error(
                f"testCases[{index}]: missing label"
            )

        if input_value is None:
            result.error(
                f"testCases[{index}]: missing value"
            )

        elif not input_value.strip():
            result.error(
                f"testCases[{index}]: empty value"
            )


def validate_hidden_cases(problem_text, result):

    value = extract_field(problem_text, "hiddenCases")

    if not value:
        return

    cases = extract_array_objects(value)

    if len(cases) < MIN_HIDDEN_CASES:
        result.error(
            f"Minimum {MIN_HIDDEN_CASES} hiddenCases required. "
            f"Found {len(cases)}."
        )

    seen = set()

    for index, case in enumerate(cases, 1):

        input_value = strip_quotes(
            extract_field(case, "input")
        )

        expected = strip_quotes(
            extract_field(case, "expected")
        )

        if input_value is None:
            result.error(
                f"hiddenCases[{index}]: missing input"
            )

        if expected is None:
            result.error(
                f"hiddenCases[{index}]: missing expected"
            )

        key = (input_value, expected)

        if key in seen:
            result.warning(
                f"hiddenCases[{index}]: duplicate case"
            )

        seen.add(key)


# ============================================================
# TRY OPTIONS
# ============================================================

def validate_try_options(problem_text, result):

    value = extract_field(problem_text, "tryOptions")

    if not value:
        return

    options = extract_array_objects(value)

    if len(options) < MIN_TRY_OPTIONS:
        result.error(
            f"Minimum {MIN_TRY_OPTIONS} tryOptions required. "
            f"Found {len(options)}."
        )

    option_values = []

    for index, option in enumerate(options, 1):

        val = strip_quotes(
            extract_field(option, "val")
        )

        label = strip_quotes(
            extract_field(option, "label")
        )

        if val is None:
            result.error(
                f"tryOptions[{index}]: missing val"
            )

        if label is None:
            result.error(
                f"tryOptions[{index}]: missing label"
            )

        option_values.append(val)

    duplicates = [
        value
        for value, count in Counter(option_values).items()
        if count > 1
    ]

    for duplicate in duplicates:
        result.warning(
            f"Duplicate tryOption value: {duplicate}"
        )

    correct = strip_quotes(
        extract_field(problem_text, "tryCorrect")
    )

    if correct is None:
        result.error(
            "tryCorrect is missing"
        )

    elif correct not in option_values:
        result.error(
            f"tryCorrect '{correct}' "
            f"does not exist in tryOptions"
        )

    try_input = strip_quotes(
        extract_field(problem_text, "tryInput")
    )

    if not try_input:
        result.error(
            "tryInput is empty"
        )


# ============================================================
# CODE VALIDATION
# ============================================================

def validate_code(problem_text, result):

    default_code = extract_field(
        problem_text,
        "defaultCode"
    )

    runner_template = extract_field(
        problem_text,
        "runnerTemplate"
    )

    if not default_code:
        result.error(
            "defaultCode is missing"
        )
        return

    if not runner_template:
        result.error(
            "runnerTemplate is missing"
        )
        return

    # Check all languages
    for language_id, language_name in LANGUAGES.items():

        # Search specifically for:
        # '63': '...'
        # '63': `...`
        # '63': "..."
        pattern = rf"['\"]{language_id}['\"]\s*:"

        if not re.search(pattern, default_code):

            result.error(
                f"defaultCode missing {language_name} "
                f"(language ID {language_id})"
            )

        if not re.search(pattern, runner_template):

            result.error(
                f"runnerTemplate missing {language_name} "
                f"(language ID {language_id})"
            )

    # JavaScript starter code
    js_match = re.search(
        r"""['"]63['"]\s*:\s*(['"`])([\s\S]*?)\1""",
        default_code
    )

    if js_match:

        js_code = js_match.group(2)

        if not re.search(
            r"\bfunction\s+\w+\s*\(",
            js_code
        ):
            result.error(
                "JavaScript defaultCode does not appear "
                "to contain a function"
            )

        if "Write your logic here" not in js_code:
            result.warning(
                "JavaScript defaultCode does not contain "
                "the standard starter placeholder"
            )

    # JavaScript runner
    runner_match = re.search(
        r"""['"]63['"]\s*:\s*(['"`])([\s\S]*?)\1""",
        runner_template
    )

    if runner_match:

        js_runner = runner_match.group(2)

        if "{{USER_CODE}}" not in js_runner:
            result.error(
                "JavaScript runnerTemplate missing "
                "{{USER_CODE}}"
            )


# ============================================================
# PLACEHOLDER VALIDATION
# ============================================================

def validate_placeholders(problem_text, result):

    lower_text = problem_text.lower()

    for placeholder in PLACEHOLDERS:

        if placeholder.lower() in lower_text:

            result.warning(
                f"Possible placeholder content detected: "
                f"'{placeholder}'"
            )


# ============================================================
# PROBLEM VALIDATION
# ============================================================

def validate_problem(problem_text):

    problem_id = strip_quotes(
        extract_field(problem_text, "id")
    )

    if not problem_id:
        problem_id = "UNKNOWN_ID"

    result = ProblemResult(problem_id)

    validate_required_fields(
        problem_text,
        result
    )

    validate_basic_fields(
        problem_text,
        result
    )

    validate_examples(
        problem_text,
        result
    )

    validate_test_cases(
        problem_text,
        result
    )

    validate_hidden_cases(
        problem_text,
        result
    )

    validate_try_options(
        problem_text,
        result
    )

    validate_code(
        problem_text,
        result
    )

    validate_placeholders(
        problem_text,
        result
    )

    return result


# ============================================================
# REPORT
# ============================================================

def print_report(results):

    print()
    print("=" * 75)
    print("              JAVASCRIPT CONTENT VALIDATION")
    print("=" * 75)

    total = len(results)
    passed = sum(r.passed for r in results)
    failed = total - passed
    warnings = sum(len(r.warnings) for r in results)

    print()
    print(f"Total Problems : {total}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")
    print(f"Warnings       : {warnings}")

    print()
    print("-" * 75)
    print("PROBLEM RESULTS")
    print("-" * 75)

    for result in results:

        if result.passed:
            status = "PASS ✓"
        else:
            status = "FAIL ✗"

        warning_text = ""

        if result.warnings:
            warning_text = (
                f"  ({len(result.warnings)} warning(s))"
            )

        print(
            f"{status:<10} "
            f"{result.problem_id}"
            f"{warning_text}"
        )

    # Detailed failures
    failures = [
        r for r in results
        if not r.passed
    ]

    if failures:

        print()
        print("=" * 75)
        print("DETAILED ERRORS")
        print("=" * 75)

        for result in failures:

            print()
            print(f"❌ {result.problem_id}")

            for error in result.errors:
                print(f"   ERROR: {error}")

            for warning in result.warnings:
                print(f"   WARNING: {warning}")

    # Warnings for passed problems
    passed_with_warnings = [
        r for r in results
        if r.passed and r.warnings
    ]

    if passed_with_warnings:

        print()
        print("=" * 75)
        print("WARNINGS")
        print("=" * 75)

        for result in passed_with_warnings:

            print()
            print(f"⚠ {result.problem_id}")

            for warning in result.warnings:
                print(f"   {warning}")

    print()
    print("=" * 75)

    if failed == 0:
        print("STATUS: PASSED ✓")
    else:
        print("STATUS: FAILED ✗")

    print("=" * 75)
    print()


# ============================================================
# MAIN
# ============================================================

def main():

    if len(sys.argv) != 2:

        print(
            "Usage:\n"
            "  python validate_js_content.py content.js"
        )

        sys.exit(1)

    filename = Path(sys.argv[1])

    if not filename.exists():

        print(
            f"ERROR: File not found: {filename}"
        )

        sys.exit(1)

    try:

        text = filename.read_text(
            encoding="utf-8"
        )

    except Exception as e:

        print(
            f"ERROR: Could not read file: {e}"
        )

        sys.exit(1)

    try:

        problems_block = extract_problems_block(
            text
        )

        problem_objects = extract_problem_objects(
            problems_block
        )

    except Exception as e:

        print(
            f"ERROR: Could not parse problems array:\n"
            f"{e}"
        )

        sys.exit(1)

    if not problem_objects:

        print(
            "ERROR: No problem objects found."
        )

        sys.exit(1)

    results = []

    for problem in problem_objects:

        result = validate_problem(
            problem
        )

        results.append(result)

    # Duplicate IDs
    ids = [
        r.problem_id
        for r in results
        if r.problem_id != "UNKNOWN_ID"
    ]

    duplicates = [
        item
        for item, count in Counter(ids).items()
        if count > 1
    ]

    for duplicate in duplicates:

        matching = [
            r for r in results
            if r.problem_id == duplicate
        ]

        for result in matching:
            result.error(
                f"Duplicate problem ID: {duplicate}"
            )

    print_report(results)

    if any(not r.passed for r in results):
        sys.exit(1)

    sys.exit(0)


if __name__ == "__main__":
    main()