
import random
import matplotlib.pyplot as plt

# Lists to store coordinates of points inside and outside the circle
inside_x = []
inside_y = []
outside_x = []
outside_y = []

# Get the total number of random points from the user
n = int(input("Enter the number of points: "))

# Generate random points within the square [-1, 1] × [-1, 1]
for _ in range(n):
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)

    # Check whether the point lies inside or on the unit circle
    # Equation of the unit circle: x² + y² = 1
    if (x**2) + (y**2) <= 1:
        inside_x.append(x)
        inside_y.append(y)
    else:
        outside_x.append(x)
        outside_y.append(y)

# Plot points inside the circle in blue
plt.scatter(inside_x, inside_y, color="blue", s=5)

# Plot points outside the circle in red
plt.scatter(outside_x, outside_y, color="red", s=5)

# Draw the unit circle centred at the origin (0, 0)
circle = plt.Circle((0, 0), 1, fill=False, color="black")
plt.gca().add_patch(circle)

# Set the boundaries of the plotting area
plt.xlim(-1, 1)
plt.ylim(-1, 1)

# Maintain equal scaling on both axes to preserve the circular shape
plt.gca().set_aspect("equal")

# Add a title and display the visualization
plt.title("Monte Carlo Pi Estimation")
plt.show()

# Estimate Pi using the ratio of points inside the circle to total points
pi_estimate = 4 * len(inside_x) / n

# Calculate the absolute error of the estimation
error = abs(3.14159265 - pi_estimate)

# Display the estimated value of Pi and its error
print("Estimated Pi:", pi_estimate)
print("Error:", error)

