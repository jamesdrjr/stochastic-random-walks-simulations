# Stochastic Random Walks & Monte Carlo Simulations

Pure-Python Monte Carlo simulations illustrating fluctuation theory and combinatorial results from William Feller's *Introduction to Probability Theory* (Vol. I), developed as part of directed undergraduate research in stochastic processes at Clark University (Advisor: Prof. Michael Satz).

![Discrete Arc Sine Distribution Histogram](Figure_1.png)

## Contents
- `arc_sine_monte_carlo.py` — 100,000-walk simulation of the last return to the origin (Discrete Arc Sine Distribution of Order *n*)
- `galton_rank_monte_carlo.py` — Monte Carlo simulation for Galton's rank-order test
- `players_galton_rank_order.py` & `football_players_height.py` — Applied rank-order comparison using empirical soccer player height data
- `Figure_1.png` — Discrete Arc Sine Distribution histogram (Order 200, 100,000 walks)

## Usage
Ensure `matplotlib` is installed, then run any simulation script directly:

```bash
python arc_sine_monte_carlo.py
python galton_rank_monte_carlo.py
