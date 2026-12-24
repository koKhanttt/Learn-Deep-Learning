def compute_output(w, x):
    z = 0.0

    for i in range(len(w)):
        z += x[i] * w[i]
    if z < 0:
        return -1
    else:
        return 1

W = [0.9, -0.6, -0.5]
X = [1, -1, -1]

print(compute_output(W, X))