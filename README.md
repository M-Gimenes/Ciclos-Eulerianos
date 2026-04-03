# Eulerian Cycles — Hierholzer's Algorithm

A Python implementation of **Hierholzer's Algorithm** to find Eulerian Paths and Cycles in undirected graphs, with step-by-step animated visualization.

## Overview

This project explores a classical problem in Graph Theory: determining whether a graph contains an **Eulerian Cycle** (a closed trail visiting every edge exactly once) or an **Eulerian Path** (an open trail doing the same). The algorithm runs, detects the graph type, finds the trail, and exports an animated GIF of the traversal.

The sample graphs use a satellite-and-stars metaphor — nodes are stars and edges are communication links that a satellite must traverse.

## How It Works

1. **Input** — reads a `.txt` file where each line defines an edge as `u v`.
2. **Property check** — verifies connectivity and counts odd-degree nodes:
   - 0 odd-degree nodes → Eulerian Cycle
   - 2 odd-degree nodes → Eulerian Path
   - Otherwise → no Eulerian trail exists
3. **Hierholzer's Algorithm** — efficiently finds the trail by extending sub-cycles iteratively using a stack.
4. **Visualization** — renders a frame-by-frame animation with `matplotlib` (no NetworkX dependency) and saves it as a GIF.

## Demo

| Eulerian Cycle | Eulerian Path |
|:-:|:-:|
| ![Eulerian Cycle animation](hierholzer_animation_cycle.gif) | ![Eulerian Path animation](hierholzer_animation_path.gif) |

## Usage

```bash
python hierholzer_solver.py <graph_file.txt>
```

Two sample graphs are included:

| File | Type |
|---|---|
| `satellite_graph_cycle.txt` | Eulerian Cycle (all vertices have even degree) |
| `satellite_graph_path.txt` | Eulerian Path (exactly 2 vertices have odd degree) |

## Tech Stack

- **Language:** Python 3
- **Library:** `matplotlib` — animation and plotting
- **Concepts:** Graph Theory, Adjacency Lists, Stack-based traversal

## Graph Input Format

```
# Lines starting with '#' are comments
1 2
2 3
3 1
```

Each line defines an undirected edge between two integer-labeled nodes.
