# SIR Simulation with Vaccination Strategies

## About

This project was developed by **Grecia Arias**, a Data Science student at the Escuela Nacional de Estudios Superiores (ENES) Morelia, UNAM, in Morelia, Mexico.

It studies how the timing of vaccination changes the course of an outbreak, using an SIR model with a vaccinated group and comparing preventive and reactive strategies. It is part of my work on mathematical modeling and numerical simulation in Python.

- GitHub: [@Grelani](https://github.com/Grelani)
- Course: Simulation and modeling
- Contact: greciaariaass@gmail.com

## Objective

Simulate the spread of an infectious disease and compare two vaccination strategies:

- **Preventive:** vaccination starts on day 0
- **Reactive:** vaccination starts when infections reach a certain threshold

The goal is to determine how vaccination timing affects the epidemic.

## Methodology

### 1. Model Selection

We use the **SIRV model**, which divides the population into four groups:

- **S:** Susceptible
- **I:** Infected
- **R:** Recovered
- **V:** Vaccinated

This model allows us to study how infections and vaccination change over time.

### 2. Model Observation

We begin with a population of 1,000 people, including one infected individual.

Without vaccination, infections increase, reach a peak, and eventually decrease.

### 3. Theoretical Background

The SIRV model uses differential equations to describe the spread of an infection and the effects of vaccination.

We assume a closed population, lasting immunity after recovery, and fully effective vaccination.

The model is based on the epidemiological approaches discussed by Marinov and Marinova (2022) and Lin et al. (2024).

### 4. Mathematical Model

The system is described by:

$$
\frac{dS}{dt}=-\beta\frac{SI}{N}-\nu(t)S
$$

$$
\frac{dI}{dt}=\beta\frac{SI}{N}-\gamma I
$$

$$
\frac{dR}{dt}=\gamma I
$$

$$
\frac{dV}{dt}=\nu(t)S
$$

Where:

- $\beta = 0.3$: transmission rate
- $\gamma = 0.1$: recovery rate
- $\nu(t)$: vaccination rate
- $N = 1000$: total population

The initial conditions are:

- $S(0) = 999$
- $I(0) = 1$
- $R(0) = V(0) = 0$

### 5. Numerical Method

The simulation implements the **classical Runge–Kutta method of order four
(RK4)** directly in Python. The plot uses a fixed integration step of one day.
The method combines four slopes to match the Taylor expansion of the solution
through order four.

Vaccination begins on day 0 in the preventive strategy. In the reactive
strategy, the threshold of 50 infected people is checked at the start of each
day. Once active, the vaccination rate is 0.02 per day.

### 6. Implementation

`vacunacion.py` defines the SIRV equations, implements RK4, and stores the
four population counts for each day. `main.py` runs both vaccination
strategies and plots eight curves. Solid lines represent preventive
vaccination, and dashed lines represent reactive vaccination.

Install Matplotlib with `python -m pip install matplotlib`, then run
`python main.py`. The script saves the plot in
`resultados/simulacion_sirv.png`. Git ignores this output folder.
Run `python main.py --animar` to also save a GIF in
`resultados/simulacion_sirv.gif`. The animation shows the curves over time
and reveals each equilibrium marker on its corresponding day.

The approximate equilibrium is the first iteration
from which all four daily changes stay below 0.01 people through day 400,
with at least seven consecutive days below that threshold.

A 400-day simulation horizon was used to observe stabilization in both
strategies. Extending the simulation to 500 days with the same parameters
yielded the same approximate equilibrium days: 349 for preventive
vaccination and 301 for reactive vaccination.

## Results

![SIRV trajectories under preventive and reactive vaccination](docs/simulacion_sirv.png)

![Animation of the SIRV trajectories showing when each strategy reaches approximate equilibrium](docs/simulacion_sirv.gif)

Preventive vaccination reduced the simulated peak from 213.8 to 45.8
simultaneous infections per 1,000 people, a decrease of about 79%.
The peaks occurred on day 36 for reactive vaccination and day 41 for
preventive vaccination. This agrees qualitatively with Matrajt and Longini
(2010), whose simulations also showed greater mitigation when vaccination
started earlier. [Figure 3](https://doi.org/10.1371/journal.pone.0013767.g003)

### Numerical convergence

The RK4 step was halved repeatedly using `simular(preventiva, subpasos=n)`,
where the step is $h=1/n$ days. The vaccination rule and the evaluation of
equilibrium stayed on the daily grid. Each run was compared with a reference
run using $h=1/256$ day. The table reports the maximum absolute difference
across all four groups and all recorded days, in people.

| RK4 step (days) | Preventive | Reactive |
| ---: | ---: | ---: |
| 1 | 1.47e-3 | 7.39e-3 |
| 0.5 | 9.82e-5 | 4.98e-4 |
| 0.25 | 6.34e-6 | 3.24e-5 |
| 0.125 | 4.03e-7 | 2.06e-6 |

The observed order approaches four in both strategies. The total population
stayed at 1,000 within rounding error, and the approximate equilibrium was
unchanged at day 349 for preventive vaccination and day 301 for reactive
vaccination. These checks support numerical consistency. Validation for a
specific outbreak would require comparison with observed data.

## References

- Marinov and Marinova (2022). [Adaptive SIR model with vaccination](https://www.nature.com/articles/s41598-022-20276-7).
- Lin et al. (2024). [Quantifying indirect and direct vaccination effects arising in the SIR model](https://pubmed.ncbi.nlm.nih.gov/39288818/).
- Matrajt and Longini (2010). [Optimizing vaccine allocation at different points in time during an epidemic](https://doi.org/10.1371/journal.pone.0013767).
