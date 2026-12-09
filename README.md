
# Dijkstra's Algorithm Visualizer

An interactive Python application designed to visualize Dijkstra's shortest-path algorithm and demonstrate how graph theory and data structures can be used to solve shortest-path problems.

## Project Overview

Dijkstra's algorithm is a graph traversal algorithm that finds the shortest path from a starting node to other nodes in a weighted graph with non-negative edge weights.

Goal: to develop an interactive visualization tool that illustrates how the algorithm explores a graph, evaluates possible paths, and determines the shortest route between two points.

By visualizing the algorithm's execution, this project aims to make the underlying logic of shortest-path computation easier to understand.

## Objectives

- Implement Dijkstra's shortest-path algorithm in Python.
- Apply graph theory and fundamental data structures to a practical problem.
- Use a priority queue to efficiently select the next node to explore.
- Visualize the algorithm's progression through a weighted graph.
- Explore algorithmic efficiency and time complexity.

## Planned Features

- Interactive grid-based environment.
- Selection of starting and destination nodes.
- Ability to add obstacles or walls.
- Step-by-step visualization of explored nodes.
- Highlighting of the shortest path once the algorithm completes.
- Display of shortest-path distance and number of explored nodes.

## Technologies

- **Python** – Core programming language.
- **heapq** – Priority queue implementation for efficient node selection.
- **Streamlit** – Planned framework for the interactive user interface.
- **Git & GitHub** – Version control and project management.

## Algorithm

The project uses Dijkstra's algorithm, which operates by maintaining the shortest known distance from the starting node to each other node.

At each iteration, the algorithm:

1. Selects the unvisited node with the smallest known distance.
2. Examines its neighboring nodes.
3. Calculates the distance to each neighbor through the current node.
4. Updates a neighbor's distance if a shorter path is found.
5. Repeats until the destination is reached or all reachable nodes have been explored.

A priority queue is used to efficiently retrieve the next node with the smallest tentative distance.

## Project Status

**In Progress**

The initial implementation of the algorithm's data structures and initialization logic has been completed. Further development will focus on implementing the main algorithm, reconstructing shortest paths, and building the interactive visualization.

## Future Improvements

- Add adjustable visualization speed.
- Allow users to customize edge weights.
- Implement A* search for comparison with Dijkstra's algorithm.
- Display algorithm performance statistics.

## Learning Outcomes

This project provides an opportunity to strengthen practical programming skills and explore:

- Graph representations and graph traversal.
- Data structures, including dictionaries and priority queues.
- Algorithm design and problem-solving.
- Time and space complexity analysis.
- Interactive application development.

---

*Developed as a personal programming project to strengthen foundations in computer science and algorithmic problem-solving.*
