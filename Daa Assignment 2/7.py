import math

# Function to calculate distance between two points
def distance(p1, p2):
    return math.sqrt((p1[0]-p2[0]) ** 2 + (p1[1]-p2[1]) ** 2)

# Brute force method for small number of points
def brute_force(points):
    min_dist = float('inf')
    pair = ()
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            dist = distance(points[i], points[j])
            if dist < min_dist:
                min_dist = dist
                pair = (points[i], points[j])
    return min_dist, pair

# Function to check the strip area near the dividing line
def check_strip(strip, dist):
    min_strip_dist = dist
    pair = ()
    strip.sort(key=lambda point: point[1])  # sort by y-coordinate

    for i in range(len(strip)):
        for j in range(i + 1, len(strip)):
            if (strip[j][1] - strip[i][1]) >= min_strip_dist:
                break
            d = distance(strip[i], strip[j])
            if d < min_strip_dist:
                min_strip_dist = d
                pair = (strip[i], strip[j])
    return min_strip_dist, pair


def closest_pair_algo(points_sorted_x, points_sorted_y):
    n = len(points_sorted_x)

    # Base case
    if n <= 3:
        return brute_force(points_sorted_x)

    mid = n // 2
    mid_point = points_sorted_x[mid]

    left_x = points_sorted_x[:mid]
    right_x = points_sorted_x[mid:]
    left_y = [p for p in points_sorted_y if p[0] <= mid_point[0]]
    right_y = [p for p in points_sorted_y if p[0] > mid_point[0]]

    d_left, pair_left = closest_pair_algo(left_x, left_y)
    d_right, pair_right = closest_pair_algo(right_x, right_y)

    # Choose smaller distance
    if d_left < d_right:
        d_min = d_left
        best_pair = pair_left
    else:
        d_min = d_right
        best_pair = pair_right

    # Create strip near midline
    strip = [p for p in points_sorted_y if abs(p[0] - mid_point[0]) < d_min]

    # Check strip for closer pair
    d_strip, pair_strip = check_strip(strip, d_min)

    # Return overall best
    if d_strip < d_min:
        return d_strip, pair_strip
    else:
        return d_min, best_pair



points = [(2, 3), (12, 30), (5, 1), (3, 4), (12, 10), (40, 50)]
points_x = sorted(points, key=lambda p: p[0])
points_y = sorted(points, key=lambda p: p[1])

min_dist, closest_points = closest_pair_algo(points_x, points_y)

print("Points:", points)
print("Closest Points:", closest_points)
print("Minimum Distance:", min_dist)