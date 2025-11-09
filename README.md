# Thin-Film Deposition — Toy Model (ASCII Simulation)

This project simulates a basic **Physical Vapor Deposition (PVD)** process using a toy model in Python.  
Inspired by real lab experiments I conducted on PVD machines from **VINCI Technologies** and **Plassys Bestek**, this project translates experimental intuition into a **reproducible 2D ASCII simulation**.

> 💡 This project was created just after I obtained my PCEP certification (Python Essentials 1) and during my training for PCAP.  
> It's part of my learning journey — using code to model physical phenomena I know from the lab.

---

## 🎯 Objectives

- Simulate thin-film growth on a 2D grid (20 × 20)
- Apply a **sticking probability `p`** at each atom drop
- Visualize how adhesion probability affects:
  - Film **roughness**
  - **Average thickness**
  - **Column distribution**
- Compare different values of `p` (0.3 → 0.9)
- Provide visual outputs (ASCII rendering) and basic statistics

---

## ⚙️ Model Description

| Parameter             | Value / Role                                 |
|-----------------------|----------------------------------------------|
| Grid size             | `Hmax = 20`, `L = 20` (20 rows × 20 columns) |
| Number of atoms       | `N = 200`                                    |
| Adhesion probability  | `p ∈ {0.3, 0.5, 0.7, 0.9}`                   |
| Random seed           | `random.seed(42)` (for reproducibility)      |

Atoms fall vertically from a random position `x` at the top of the grid.  
They stick if `random.random() <= p`. Otherwise, they bounce and are ignored.

---

## 📊 Output

For each run, the script provides:

- An **ASCII visualization** of the thin film surface
- Key statistics:
  - Average height
  - Maximum height
  - Index of highest column
  - Mean roughness (average deviation from mean height)

---

## 🧠 Concepts Practiced (PCEP Level)

- Lists and nested lists
- Functions with return values
- Loops (`for`, `while`)
- Conditional logic
- Modules: `random`, `time`
- ASCII-based visualization with `print()` and `"".join()`

---

## 🚀 Example Results

- **Low p (0.3)** → sparse surface, high roughness  
- **High p (0.9)** → compact growth, smooth surface  
- Grid updates every 20 atoms  
- Each run is fully reproducible (fixed seed)

---

## 🔭 Future Extensions (PCAP Level & Beyond)

- Add lateral diffusion (side sticking)
- Include surface energy constraints
- Graph height profiles (using `matplotlib`)
- Export data as `.csv` for external analysis

---

## 📁 Files

- `PVD_toy_model.py` – main simulation script  
- `README.md` – project overview (this file)  
- (Optional) `examples/` folder for screenshots or results
Postdoctoral Researcher | Aspiring Scientific Python Developer  
[LinkedIn](https://www.linkedin.com/in/gweha-nyoma/) | [GitHub](https://github.com/Danny2405)
