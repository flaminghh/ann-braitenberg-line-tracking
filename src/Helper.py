import numpy as np
import scipy.interpolate as si
from sklearn.neighbors import NearestNeighbors


def bspline(cv, n=100, degree=3, periodic=False):
    """ Calculate n samples on a bspline

            cv :      Array ov control vertices
            n  :      Number of samples to return
            degree:   Curve degree
            periodic: True - Curve is closed
                        False - Curve is open
        """

    # If periodic, extend the point array by count+degree+1
    cv = np.asarray(cv)
    count = len(cv)

    if periodic:
        factor, fraction = divmod(count + degree + 1, count)
        cv = np.concatenate((cv,) * factor + (cv[:fraction],))
        count = len(cv)
        degree = np.clip(degree, 1, degree)

    # If opened, prevent degree from exceeding count-1
    else:
        degree = np.clip(degree, 1, count - 1)

    # Calculate knot vector
    kv = None
    if periodic:
        kv = np.arange(0 - degree, count + degree + degree - 1)
    else:
        kv = np.clip(np.arange(count + degree + 1) - degree, 0, count - degree)

    # Calculate query range
    u = np.linspace(periodic, (count - degree), n)

    # Calculate result
    return np.array(si.splev(u, (kv, cv.T, degree))).T


def line_intersect(Ax1, Ay1, Ax2, Ay2, Bx1, By1, Bx2, By2):
    """ returns a (x, y) tuple or None if there is no intersection """
    d = (By2 - By1) * (Ax2 - Ax1) - (Bx2 - Bx1) * (Ay2 - Ay1)
    if d:
        uA = ((Bx2 - Bx1) * (Ay1 - By1) - (By2 - By1) * (Ax1 - Bx1)) / d
        uB = ((Ax2 - Ax1) * (Ay1 - By1) - (Ay2 - Ay1) * (Ax1 - Bx1)) / d
    else:
        return
    if not (0 <= uA <= 1 and 0 <= uB <= 1):
        return
    x = Ax1 + uA * (Ax2 - Ax1)
    y = Ay1 + uA * (Ay2 - Ay1)

    return x, y


def rand_knot(num_p, rng):
    """
    Returns random knots depending on a given number of points
    """
    cv = rng.uniform(low=0.08, high=0.92, size=(num_p, 2))  # np.random.random((num_p,2))
    # cv[:, 1] = cv[:, 1]*0.5
    x = cv[:, 0]
    y = cv[:, 1]
    idx = rng.permutation(x.size)
    x = x[idx]
    y = y[idx]

    # plt.plot(x, y)
    # plt.show()
    # plt.plot(cv[:,0],cv[:,1], 'o-', label='Control Points')

    points = np.c_[x, y]

    clf = NearestNeighbors(n_neighbors=2).fit(points)
    G = clf.kneighbors_graph()

    import networkx as nx

    T = nx.from_scipy_sparse_matrix(G)

    paths = [list(nx.dfs_preorder_nodes(T, i)) for i in range(len(points))]

    mindist = np.inf
    minidx = 0

    for i in range(len(points)):
        p = paths[i]  # order of nodes
        ordered = points[p]  # ordered nodes
        # find cost of that order by the sum of euclidean distances between points (i) and (i+1)
        cost = (((ordered[:-1] - ordered[1:]) ** 2).sum(1)).sum()

        if cost < mindist:
            mindist = cost
            minidx = i

    opt_order = paths[minidx]

    xx = x[opt_order]
    yy = y[opt_order]

    # plt.plot(xx, yy)
    # plt.show()
    cv = np.transpose([xx, yy])
    return cv

def total_distance(x, y):
    """
    Calculates the total distance of the route with n x-points and n y-points.
    """
    dist_all = 0

    for a in range(len(x) - 1):
        dist_all = dist_all + np.math.sqrt((x[a]-x[a + 1])**2 + (y[a]-y[a + 1])**2)

    return dist_all

if __name__ == "__main__":
    print("Helper.py is not executable.")
    print("This file includes some mathematical support functions for Track.py.")