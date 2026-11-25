# Helper module used in Day 8 import demos

DEFAULT_CURRENCY = "INR"


def calc_total(amounts):
    return sum(amounts)


def calc_average(amounts):
    if len(amounts) == 0:
        return 0
    return sum(amounts) / len(amounts)


if __name__ == "__main__":
    # Runs only when executed directly, not when imported
    print("Testing calc_helper:", calc_total([100, 200, 300]))
