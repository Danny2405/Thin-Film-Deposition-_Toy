import random
import time

"""
Context: I built this project after earning my PCEP certification and during my
PCAP Python Essentials 2 | PCAP-31-03 training. Please don’t be too harsh if the
form or style isn’t fully “professional” — my goal was to practice with a small,
scientifically inspired project.

Simulation of a discrete physical vapor deposition (PVD) model.
In this toy model, atoms arrive one by one on a 2D surface (grid) and adhere if they find a free site,
based on a given adhesion probability.

The goal is to roughly reproduce:

- the growth of a thin film,
- local height fluctuations,
- the influence of the adhesion probability on the final structure.
"""

############################################
############################################
############################################
# Project:Thin Film Deposition (Toy Model) #
############################################
############################################
############################################

# Part I: Initialization and basic deposition

Hmax = 20  # Maximum thickness of the thin film
L = 20     # Width of the film
N = 200    # Number of atoms

def initial_area(y, x):  
    # Initialize a board with '.' to represent empty positions
    board = [["." for i in range(x)] for j in range(y)]  
    return board

area_i = initial_area(Hmax, L)

# Display the matrix in a readable format
def suitable_output(matrix): 
    for i in range(Hmax): 
        print(" ".join(matrix[i])) 

suitable_output(area_i)

random.seed(42)  # Fix the random seed for reproducibility

# This function simulates the deposition process for one atom
def deposition_atome(matrix, p):  
    first_atom_position = random.randint(0, L-1)
    y = 0
    adhesion = random.random()
    while y < Hmax - 1:  # Stop at the last layer (index Hmax - 1)
        y += 1
        if y != Hmax - 1:
            if matrix[y][first_atom_position] == "#" and adhesion <= p:
                matrix[y-1][first_atom_position] = "#"  
                return matrix
            elif matrix[y][first_atom_position] == "#" and adhesion > p:
                return matrix
            elif matrix[y][first_atom_position] == ".":
                continue  # Continue descending
        elif y == Hmax - 1:
            if matrix[y][first_atom_position] == "." and adhesion <= p:
                matrix[y][first_atom_position] = "#"
                return matrix
            elif matrix[y][first_atom_position] == "#" and adhesion <= p:
                matrix[y-1][first_atom_position] = "#"
                return matrix
            else:
                return matrix

print("-------------------------------------------------")
print("------------------ Part I -----------------------")
print("-------------------------------------------------")
print()

for i in range(N):  # Repeat the deposition process N times
    deposition_atome(area_i, 0.7)

print(" Simulate the growth of a thin film by random atom deposition.")
suitable_output(deposition_atome(area_i, 0.7))

# Function to compute statistics of the resulting film
def average_fun(matrix):
    rugosity = 0
    list_atom = []  # List storing the number of atoms in each column
    for x in range(L): 
        compteur = 0
        for y in range(Hmax): 
            if matrix[y][x] == "#":
                compteur += 1
        list_atom.append(compteur)
    average_thickness = sum(list_atom) / len(list_atom)
    max_atom = max(list_atom)
    index_max = list_atom.index(max_atom) + 1
    for i in list_atom: 
        rugosity += abs(i - average_thickness)
    rugosity /= len(list_atom)
    return [average_thickness, max_atom, index_max, round(rugosity, 2)]

print()
print("Average film thickness = ", average_fun(area_i)[0])
print("Maximum height = ", average_fun(area_i)[1])
print("Column with the highest stack = ", average_fun(area_i)[2])
print("Stack roughness (average deviation from mean height) = ", average_fun(area_i)[3])

print()
print()
print("-------------------------------------------------")
print("------------------ Part II ----------------------")
print("-------------------------------------------------")


# Part II: Time evolution and probability effects

# Re-initialize the board before simulating a new deposition
area_i = initial_area(Hmax, L)

print()
print("Display the average thickness every 20 iterations.")
print()
for i in range(N): 
    deposition_atome(area_i, 0.7)
    z = i + 1  # Step count starts at 1
    if z % 20 == 0:
        suitable_output(deposition_atome(area_i, 0.7))
        print("Step " + str(z) + " | Average thickness = " + str(average_fun(area_i)[0]))
        print()
        time.sleep(0.5)  # Pause for better readability

# Compare final structures with different adhesion probabilities
area_i = initial_area(Hmax, L)

print()
print("Compare the film growth for p = 0.3, 0.5, 0.7, 0.9")
list_of_probability = [0.3, 0.5, 0.7, 0.9]
for prob in list_of_probability:
    for i in range(N): 
        deposition_atome(area_i, prob)
    print("p = " + str(prob) + 
          " -> Average thickness = " + str(average_fun(area_i)[0]) + 
          " | Roughness = " + str(average_fun(area_i)[3]))
    print()
    area_i = initial_area(Hmax, L)
