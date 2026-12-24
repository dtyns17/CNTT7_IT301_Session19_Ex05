from gom_tuyen import find_route


def test_empty_list():
    assert find_route([], "Q1-01") is None


def test_single_item():
    assert find_route(["Q1-01"], "Q1-01") == 0
    assert find_route(["Q1-01"], "BT-02") is None
    assert find_route(["Q1-01"], "TD-11") is None


def test_two_items_and_boundaries():
    routes = ["BT-02", "Q1-01"]
    assert find_route(routes, "BT-02") == 0
    assert find_route(routes, "Q1-01") == 1


def test_first_last_and_missing_values():
    routes = ["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]
    assert find_route(routes, "BT-02") == 0
    assert find_route(routes, "TD-11") == 5
    assert find_route(routes, "Q2-04") is None
    assert find_route(routes, "AA-00") is None
