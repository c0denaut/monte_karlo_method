from monte_karlo import MonteKarlo
import math


def test_initialization():
    mk = MonteKarlo(a=10, x0=5, y0=5, r=3, num_points=1000, num_exp=10)

    assert mk.a == 10, "Error square"
    assert mk.x0 == 5, "Error x"
    assert mk.y0 == 5, "Error y"
    assert mk.r == 3, "Error radius"
    assert mk.num_points == 1000, "Error points_number"
    assert mk.num_exp == 10, "Error exp_number"

    print("ok\n")


def test_exp_and_var():
    mk = MonteKarlo(a=10, x0=5, y0=5, r=3, num_points=1000, num_exp=10)

    mk.experiment()
    math_exp, variance = mk.exp_and_var()

    assert isinstance(math_exp, float), "Error exp_float"
    assert isinstance(variance, float), "Error var_float"
    assert variance >= 0, f"Error neg_var"

    print("ok")

if __name__ == "__main__":
    test_initialization()
    test_exp_and_var()
