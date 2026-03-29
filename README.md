# Eulerian Cycles (Hierholzer's Algorithm)

A Python implementation of the **Hierholzer Algorithm** to find Eulerian Paths and Cycles in graphs, including real-time animations.

## 📌 Project Overview

This project was developed to study and visualize the properties of **Eulerian Graphs**. It identifies if a given graph is Eulerian (contains a cycle) or Semi-Eulerian (contains a path) and generates an animated GIF of the traversal process.

## 🛠️ Tech Stack

* **Language:** Python 3.x
* **Libraries:** `matplotlib` (for animation and plotting).
* **Concepts:** Graph Theory, Adjacency Lists, Recursion/Stack-based traversal.

## 🏗️ How it Works

1. **Graph Input:** Reads a `.txt` file containing edge definitions (e.g., `u v`).
2. **Property Check:** Verifies if the graph is connected and checks the degrees of all nodes to determine if an Eulerian path or cycle exists.
3. **Algorithm:** Uses **Hierholzer’s Algorithm** to efficiently find the path by exploring and merging sub-cycles.
4. **Visualization:** Generates a step-by-step animation of the algorithm traversing the edges.
