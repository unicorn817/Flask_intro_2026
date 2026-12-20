from math import isqrt


def _record(trace, indices, phase):
    trace.append({'indices': list(dict.fromkeys(indices)), 'phase': phase})


def linear_search(values, target):
    trace = []
    for index, value in enumerate(values):
        _record(trace, [index], 'Linear scan')
        if value == target:
            return index, trace
    return -1, trace


def _binary_search(values, target, low, high, trace, phase='Binary search'):
    while low <= high:
        middle = low + (high - low) // 2
        _record(trace, [middle], phase)
        if values[middle] == target:
            return middle
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


def binary_search(values, target):
    trace = []
    index = _binary_search(values, target, 0, len(values) - 1, trace)
    return index, trace


def ternary_search(values, target):
    trace = []
    low, high = 0, len(values) - 1

    while low <= high:
        third = (high - low) // 3
        first_middle = low + third
        second_middle = high - third
        _record(trace, [first_middle, second_middle], 'Ternary checkpoints')

        if values[first_middle] == target:
            return first_middle, trace
        if values[second_middle] == target:
            return second_middle, trace
        if target < values[first_middle]:
            high = first_middle - 1
        elif target > values[second_middle]:
            low = second_middle + 1
        else:
            low = first_middle + 1
            high = second_middle - 1

    return -1, trace


def exponential_search(values, target):
    trace = []
    if not values:
        return -1, trace

    _record(trace, [0], 'Initial check')
    if values[0] == target:
        return 0, trace

    bound = 1
    while bound < len(values):
        _record(trace, [bound], 'Range expansion')
        if values[bound] >= target:
            break
        bound *= 2

    index = _binary_search(
        values,
        target,
        bound // 2,
        min(bound, len(values) - 1),
        trace,
    )
    return index, trace


def interpolation_search(values, target):
    trace = []
    low, high = 0, len(values) - 1

    while low <= high:
        _record(trace, [low, high], 'Range check')
        if target < values[low] or target > values[high]:
            break

        if values[low] == values[high]:
            if values[low] == target:
                return low, trace
            break

        position = low + (
            (target - values[low]) * (high - low)
        ) // (values[high] - values[low])
        position = max(low, min(position, high))
        _record(trace, [position], 'Estimated position')

        if values[position] == target:
            return position, trace
        if values[position] < target:
            low = position + 1
        else:
            high = position - 1

    return -1, trace


def jump_search(values, target):
    trace = []
    if not values:
        return -1, trace

    jump_size = max(1, isqrt(len(values)))
    left = 0
    right = min(jump_size, len(values)) - 1

    while True:
        _record(trace, [right], 'Jump block')
        if values[right] >= target:
            break

        left = right + 1
        if left >= len(values):
            return -1, trace
        right = min(left + jump_size - 1, len(values) - 1)

    for index in range(left, right + 1):
        _record(trace, [index], 'Linear scan')
        if values[index] == target:
            return index, trace
        if values[index] > target:
            break

    return -1, trace


SEARCH_ALGORITHMS = {
    'linear': {
        'title': 'Linear Search',
        'description': 'Checks each value in order, so it works with sorted or unsorted lists.',
        'time': 'O(n)',
        'space': 'O(1)',
        'requires_sorted': False,
        'search': linear_search,
    },
    'binary': {
        'title': 'Binary Search',
        'description': 'Repeatedly halves a sorted list and checks the middle value.',
        'time': 'Best O(1); average/worst O(log n)',
        'space': 'O(1)',
        'requires_sorted': True,
        'search': binary_search,
    },
    'ternary': {
        'title': 'Ternary Search',
        'description': 'Checks two interior points and narrows a sorted list to one third.',
        'time': 'O(log₃ n)',
        'space': 'O(1)',
        'requires_sorted': True,
        'search': ternary_search,
    },
    'exponential': {
        'title': 'Exponential Search',
        'description': 'Expands the search range by doubling, then uses binary search in that range.',
        'time': 'Best O(1); average/worst O(log n)',
        'space': 'O(1)',
        'requires_sorted': True,
        'search': exponential_search,
    },
    'interpolation': {
        'title': 'Interpolation Search',
        'description': 'Estimates a likely position from the values at the ends of the search range.',
        'time': 'Average O(log log n); worst O(n)',
        'space': 'O(1)',
        'requires_sorted': True,
        'search': interpolation_search,
    },
    'jump': {
        'title': 'Jump Search',
        'description': 'Jumps through sorted blocks, then scans the block that may contain the target.',
        'time': 'O(√n)',
        'space': 'O(1)',
        'requires_sorted': True,
        'search': jump_search,
    },
}


def run_search(values, target, algorithm):
    try:
        details = SEARCH_ALGORITHMS[algorithm]
    except KeyError:
        raise ValueError('Choose a valid search algorithm.') from None

    if details['requires_sorted'] and any(
        left > right for left, right in zip(values, values[1:])
    ):
        raise ValueError(
            f"{details['title']} needs numbers in ascending order. "
            'Reorder the input or choose Linear Search.'
        )

    return details['search'](values, target)
