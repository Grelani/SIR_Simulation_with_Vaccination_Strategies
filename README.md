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

The simulation uses the **classical fourth-order Runge–Kutta method (RK4)**
with a fixed step of one day. Its weighted combination of four slopes
matches the Taylor expansion of the solution through order four.

Vaccination begins on day 0 in the preventive strategy. In the reactive
strategy, the threshold of 50 infected people is checked at the start of each
day. Once active, the vaccination rate is 0.02 per day.

The simulation is in `vacunacion.py`. Install Matplotlib with
`python -m pip install matplotlib` and run `python main.py` to generate
`resultados/simulacion_sirv.png`. Git ignores the generated results folder.

The approximate equilibrium is the first iteration
from which all four daily changes stay below 0.01 people through day 400,
with at least seven consecutive days below that threshold.
