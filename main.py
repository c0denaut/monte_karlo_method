from monte_karlo import MonteKarlo

a = float(input())
x0 = float(input())
y0 = float(input())
r = float(input())
num_points = int(input())
num_exp = 10

method = MonteKarlo(a, x0, y0, r, num_points, num_exp)
method.experiment()
math_expectation, variance = method.exp_and_var()

print(math_expectation)
print(variance)