import puzzle2 as sut


def test_distance():
    actual = sut.distance(sut.load("2/example.txt"))
    expected = 16
    assert actual == expected


def test_distance_const():
    actual = sut.distance("vvvvvv")
    expected = 35
    assert actual == expected
