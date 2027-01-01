import puzzle1 as sut


def test_common():
    actual = sut.combine(sut.common("1/example.txt", 3))
    expected = 186276
    assert actual == expected
