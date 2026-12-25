
import matplotlib.pyplot as plt
import random

# Initial coordinates
x = 0
y = 0

# Lists to store the coordinates of each step
xaxis = [0]
yaxis = [0]

# Possible directions of movement (8 directions)
options = ['up', 'down', 'left', 'right',
           'upleft', 'upright', 'downleft', 'downright']

# Take inputs from the user
w = int(input("Enter the number of walks:"))
n = int(input("Enter the number of steps:"))

# Ask whether the user wants annotations on the graph
show_annotations = input("Show annotations? (y/n): ").lower()

# Outer loop: Repeat the simulation for the specified number of walks
for _ in range(w):

    # Reset the particle's position for every new walk
    x = 0
    y = 0

    # Reset coordinate lists for the new trajectory
    xaxis = [0]
    yaxis = [0]

    # Inner loop: Perform the specified number of steps
    for _ in range(n):

        # Randomly select one of the eight directions
        choice = random.choice(options)

        # Update coordinates according to the chosen direction
        if choice == 'up':
            y += 1
        elif choice == 'down':
            y -= 1
        elif choice == 'left':
            x -= 1
        elif choice == 'upleft':
            x -= 1
            y += 1
        elif choice == 'upright':
            x += 1
            y += 1
        elif choice == 'downleft':
            x -= 1
            y -= 1
        elif choice == 'downright':
            x += 1
            y -= 1
        else:
            x += 1

        # Store the updated coordinates after every step
        xaxis.append(x)
        yaxis.append(y)

    # Plot the trajectory of the current random walk
    plt.plot(xaxis, yaxis)

    # Mark the final position of the current walk
    plt.scatter(x, y, s=50, c='green', alpha=1.0,
                label='Final Position')

    # Add annotations if requested by the user
    if show_annotations == 'y':
        plt.annotate('Starting Point', xy=(0, 0))
        plt.annotate('Final Point', xy=(x, y))

# Mark the common starting position of all walks
plt.scatter(0, 0, s=50, c='red', alpha=1.0,
            label='Starting Position')

# Configure the graph
plt.grid()
plt.title(f"8 directional 2-D {w} Random Walk for {n} steps")
plt.axis('equal')

# Display the final visualization
plt.show()

