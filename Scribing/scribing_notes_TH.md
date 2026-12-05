# Scribing Notes — Heuristic Search: A*

---

## Monday, February 9 — Heuristic Search & A*

### Overview

Today's topic: adding intelligence to graph search via **A\***.

**Shakey the Robot** was an early example of a robot that needed to find the shortest route to objects in its environment, motivating the need for smarter search.

---

### Dijkstra's Algorithm (Greedy)

- Finds the shortest path from any node to any other node in the graph
- Only interesting when edge weights differ — always chooses the lowest edge weight
- **Requires positive edge weights** (negative weights cause it to break)
- All node costs are initialized to **∞** until visited
- Tie-breaking behavior depends on implementation details

**Time Complexity:**

| Data Structure   | Time Complexity           |
|------------------|---------------------------|
| Priority Queue   | O(|V|²)                   |
| Fibonacci Heap   | O(|E| + |V| log |V|).     |

---

### What's Wrong with Dijkstra?

- Does a lot of unnecessary work, especially when searching for one specific node
- Has **no sense of progress toward a goal**, no "getting warmer or colder"
- Too slow for goal directed search

---

### A* Search

Instead of prioritizing the queue only by shortest path found so far, A* adds an **estimated distance to the goal**:

```
f(x) = g(x) + h(x)
```

| Term    | Meaning                                      |
|---------|----------------------------------------------|
| `g(x)`  | Actual cost to reach current node x          |
| `h(x)`  | **Estimated** cost from x to goal (heuristic)|
| `h*(x)` | **Actual** cost from x to goal               |

The priority queue is ordered by `f(x)`. The heuristic `h(x)` must be:
- **Cheap to compute**
- **Uniform** (consistent method of estimating)

---

### What Makes a Heuristic Bad?

We **never** want to **overestimate** the distance to the goal — doing so would cause us to deprioritize good paths.

#### Admissibility

A heuristic `h(x)` is **admissible** if, for all nodes x:

```
h(x) ≤ h*(x)
```

It never overestimates the true cost to the goal.

> **Example:** In a flat 2D plane, **Euclidean distance** (straight-line distance) is an admissible heuristic. It generalizes to any number of dimensions.

---

## Wednesday, February 18 — Consistency, Space Complexity, IDA*

### Agenda

1. Review last week's in-class exercise
2. First look at Homework 2 (A*)
3. Consistency
4. Space complexity problem: O(b^d)
   - Short detour: IDDFS
   - IDA*

---

### In-Class Exercise Review

Recap of A* behavior, functionally similar to Dijkstra's but guided by `h(x)`.

**Example (Origin → Chewtoy → Goaltown):**

Open set uses `f(x) = g(x) + h(x)`:

| Node      | Calculation          | f(x) |
|-----------|----------------------|------|
| Floodgate | 117 + 124            | 241  |
| Wobbles   | 109 + 81             | 190  |
| Chewtoy   | 130 + 42             | **172** ← dequeued first |

Closed set after: `{Origin, Chewtoy}`

| Node     | Calculation | f(x) |
|----------|-------------|------|
| Goaltown | 189 + 0     | **189** ← dequeued next |

Closed set after: `{Origin, Chewtoy, Goaltown}`

**Important:** You cannot apply a bird's eye view when looking at a graph overview, the algorithm may have undiscovered nodes, which can affect distance values.

**Time Complexity of A\*:**

| Case       | Complexity                    |
|------------|-------------------------------|
| Worst case | O(|V|²)                       |
| Best case  | O(|E| + |V| log |V|)          |

A* usually **outperforms** Dijkstra in practice.

---

### Homework 2 — A*

- Highly recommended: create a **virtual environment** and `pip install pygame`
- **Chebyshev distance** = shortest length of Manhattan distance
- Zip everything up and submit on Blackboard
- Controls:
  - Click once → set **start** point
  - Click again → set **end** point
  - Click and drag → create **obstacles**

---

### Consistency

Two desirable properties of heuristics:

#### 1. Admissibility
```
For all x:  h(x) ≤ h*(x)
```
- Guarantees **completeness** (guaranteed to find the lowest-cost path)

#### 2. Consistency
```
For all x, for all successors y:  h(x) ≤ c(x, y) + h(y)
```
```
h(goal) = 0
```
- The heuristic obeys the **triangle inequality**
- Guarantees **optimality** (guaranteed to run in fewest steps)

> **Consistency ⟹ Admissibility ⟹ Completeness ⟹ Optimality**

---

### Proof: Consistency ⟹ Admissibility

Let N₀, N₁, ..., Nₖ be an optimal path from Nₖ to N₀ (goal).

Define:
```
h*(Nₖ) = Σ c(Nᵢ, Nᵢ₋₁)  for i = 1 to k
```

**Base case:**
```
h(N₀) ≤ h*(N₀)  →  0 ≤ 0  ✓
```

**Inductive step** — assume for some node Nᵢ:
```
IH: h(Nᵢ) ≤ h*(Nᵢ)
```

By consistency:
```
h(Nᵢ₊₁) ≤ c(Nᵢ₊₁, Nᵢ) + h(Nᵢ)
         ≤ c(Nᵢ₊₁, Nᵢ) + h*(Nᵢ)    [by IH]
          = h*(Nᵢ₊₁)                 ✓
```

**Geometric intuition** (triangle inequality):
```
d(x, z) ≤ d(x, y) + d(y, z)
```
Where x = current node, y = successor node, z = goal.

This maps directly to:
```
h(x) ≤ c(x, y) + h(y)
```

---

### Space Complexity of A*

**Worst case:** O(bᵈ)

| Variable | Meaning                           |
|----------|-----------------------------------|
| b        | Branching factor (empirical estimate) |
| d        | Number of steps in solution       |

A\* can be used to solve a Rubik's Cube, but it's **impractical** at scale — you'd need to store billions of states in memory.

> This motivates memory efficient alternatives like **IDDFS** and **IDA***, covered next.
