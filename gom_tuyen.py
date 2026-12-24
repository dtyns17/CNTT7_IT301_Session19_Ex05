"""Tra cứu mã tuyến GHN bằng thuật toán tìm kiếm nhị phân."""


def find_route(routes, route):
    """Trả về chỉ số của route trong danh sách đã sắp xếp, hoặc None nếu không có.

    Điều kiện: routes phải được sắp xếp tăng dần.
    """
    lo = 0
    hi = len(routes) - 1

    while lo <= hi:
        mid = (lo + hi) // 2

        if routes[mid] == route:
            return mid
        elif routes[mid] < route:
            lo = mid + 1
        else:
            hi = mid - 1

    return None


def main():
    routes = ["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]
    queries = ["Q1-07", "BT-02", "Q1-01", "TD-11", "Q2-04", "AA-00"]

    for route in queries:
        print(f"Tuyến {route} -> {find_route(routes, route)}")


if __name__ == "__main__":
    main()
