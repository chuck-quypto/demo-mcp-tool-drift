from probe_drift.canonical import canonicalize


def test_key_order_does_not_matter():
    assert canonicalize({"a": 1, "b": 2}) == canonicalize({"b": 2, "a": 1})


def test_floats_are_rounded_to_six_places():
    assert canonicalize({"x": 0.1 + 0.2}) == canonicalize({"x": 0.3})


def test_different_values_differ():
    assert canonicalize({"x": 1}) != canonicalize({"x": 2})


def test_nested_lists_keep_order():
    assert canonicalize([1, 2]) != canonicalize([2, 1])
