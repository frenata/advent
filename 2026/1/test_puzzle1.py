import functools
import operator

import puzzle1 as sut


def test_common():
    common = sut.common()
    actual = functools.reduce(operator.mul, common[:3], 1)
    expected = 186276
    assert actual == expected
