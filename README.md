# SIR Simulation with Vaccination Strategies

A Python simulation by **Grecia Arias** (ENES Morelia, UNAM) comparing how preventive and reactive vaccination affect an outbreak.

## Run locally

Tested with Python 3.12. Create and activate a virtual environment, then run:

```bash
python -m pip install -r requirements.txt
python main.py           # Save the plot
python main.py --animar  # Save the plot and a GIFT with the animation
```

Files are saved in `resultados/`. Matplotlib renders the plot, and Pillow writes the GIF.

## Methodology

The SIRV model tracks susceptible, infected, recovered, and vaccinated people in a closed population. Recovery confers lasting immunity, and vaccination is fully effective. The simulation starts at $(S,I,R,V)=(999,1,0,0)$, with transmission rate $\beta=0.3$ and recovery rate $\gamma=0.1$ per day.

$$
\frac{dS}{dt} = -\beta\frac{SI}{N} - \nu(t)S
$$

$$
\frac{dI}{dt} = \beta\frac{SI}{N} - \gamma I
$$

$$
\frac{dR}{dt} = \gamma I
$$

$$
\frac{dV}{dt} = \nu(t)S
$$

| Symbol | Meaning |
| --- | --- |
| $t$ | Time in days. |
| $S(t)$ | Number of susceptible people at time $t$. |
| $I(t)$ | Number of people who are currently infectious at time $t$. |
| $R(t)$ | Number of recovered people at time $t$. |
| $V(t)$ | Number of vaccinated people at time $t$. |
| $N$ | Total population, $S+I+R+V=1{,}000$. |
| $\beta$ | Transmission rate per day. |
| $\gamma$ | Recovery rate per day. |
| $\nu(t)$ | Vaccination rate per susceptible person per day at time $t$. |

The derivatives $dS/dt$, $dI/dt$, $dR/dt$, and $dV/dt$ give the rate of change of each group in people per day.

The preventive strategy starts vaccinating on day 0. The reactive strategy starts when a daily check finds at least 50 infected people. Once vaccination starts, $\nu(t)=0.02$ per day.

These illustrative parameters define a hypothetical outbreak. The recovery rate implies a mean infectious period of 10 days. The basic reproduction number $R_0=\beta/\gamma=3$ is the expected number of secondary infections caused by one infectious person in a fully susceptible population. The reactive threshold corresponds to 5% of the population being infectious at the same time. Both strategies use the same vaccination rate once active, so the comparison focuses on when vaccination begins.

`vacunacion.py` solves the equations with classical fourth-order Runge–Kutta (RK4) using one-day steps by default. `main.py` runs both strategies and produces the plots.

## Results

![SIRV trajectories under preventive and reactive vaccination](docs/simulacion_sirv.png)

![Animation of the SIRV trajectories and approximate equilibrium](docs/simulacion_sirv.gif)

| Strategy | Peak infected per 1,000 | Peak day | Approximate equilibrium day |
| --- | ---: | ---: | ---: |
| Preventive (solid) | 45.8 | 41 | 349 |
| Reactive (dashed) | 213.8 | 36 | 301 |

Preventive vaccination lowered the peak by about 79%, consistent with the qualitative effect of earlier vaccination reported by Matrajt and Longini. [Figure 3](https://doi.org/10.1371/journal.pone.0013767.g003)

Approximate equilibrium starts when all four daily changes stay below 0.01 people through day 400, for at least seven consecutive days. Extending the simulation to 500 days gave the same equilibrium days.

### Numerical convergence

Compared with a reference step of 1/256 day, halving the RK4 step from 1 day down to 1/8 day reduced the maximum difference across groups and days by about 15–16 times per halving. This is consistent with fourth-order convergence. The population remained at 1,000 within rounding error.

## AI use disclosure

OpenAI Codex (GPT-6) assisted with development and documentation.

## References

- Marinov and Marinova (2022). [Adaptive SIR model with vaccination](https://www.nature.com/articles/s41598-022-20276-7).
- Lin et al. (2024). [Quantifying indirect and direct vaccination effects arising in the SIR model](https://pubmed.ncbi.nlm.nih.gov/39288818/).
- Matrajt and Longini (2010). [Optimizing vaccine allocation at different points in time during an epidemic](https://doi.org/10.1371/journal.pone.0013767).
