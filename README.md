<img src="./compute-banner.svg" width="100%" alt="Tushar Masane — HPC, AI and Linux Systems. Pune, India." />

<p align="center">
<a href="https://tusharmasane.github.io/Portfolio/"><img src="https://img.shields.io/badge/Portfolio-55eaff?style=for-the-badge" alt="Portfolio"/></a>
<a href="#activity"><img src="https://img.shields.io/badge/Contributions-152a34?style=for-the-badge" alt="Contributions"/></a>
<a href="https://www.linkedin.com/in/tushar-masane/"><img src="https://img.shields.io/badge/LinkedIn-1676aa?style=for-the-badge" alt="LinkedIn"/></a>
<a href="https://tusharmasane.github.io/Portfolio/#prompt"><img src="https://img.shields.io/badge/Terminal_CLI-60f0bc?style=for-the-badge" alt="Terminal CLI"/></a>
</p>

## `$ whoami`

I’m **Tushar Masane**, an MCA graduate trained in HPC and AI at C-DAC ACTS, Pune. I build Linux clusters and write parallel programs to run on them. My latest work connects cloud and local machines so operators can spot failures, automate routine fixes, and review riskier repairs.

I’m looking for entry-level roles in **HPC-AI and Linux systems engineering**. [Email me](mailto:tushar.masane2001@gmail.com) or [view my resume](https://tusharmasane.github.io/Portfolio/resume.pdf).

## `$ ls projects/`

<p align="center">
<a href="https://github.com/Tusharmasane/3-Node-Virtualized-HPC-Slurm-Cluster"><img width="49%" src="./tile-slurm.svg" alt="3-Node Slurm Cluster — Schedule jobs across two Linux workers. VMware   /   NFS   /   MUNGE"/></a>
<a href="https://github.com/Tusharmasane/3D_Heat_Diffusion_Solver"><img width="49%" src="./tile-heat.svg" alt="3D Heat Diffusion — Exchange grid boundaries between MPI ranks. C++17   /   OpenMPI   /   Slurm"/></a>
</p>

<p align="center">
<a href="https://tusharmasane.github.io/Portfolio/#projects"><img width="49%" src="./tile-hybrid.svg" alt="Hybrid Monitoring — Monitor cloud and local nodes. Automate repairs. Prometheus   /   Grafana   /   Ansible"/></a>
<a href="https://github.com/Tusharmasane/Smart_Waste_Management_System"><img width="49%" src="./tile-waste.svg" alt="Smart Waste Management — Forecast fill levels for 50 simulated bins. Python   /   Flask   /   scikit-learn"/></a>
</p>

<p align="center">
<a href="https://github.com/Tusharmasane/Order_Karo_App"><img width="49%" src="./tile-order.svg" alt="OrderKaro — Browse menus and place food orders. Flutter   /   Dart   /   Android"/></a>
<a href="https://github.com/Tusharmasane/ShopCentral---A-Business-Management-System"><img width="49%" src="./tile-shop.svg" alt="ShopCentral — Track inventory and generate GST invoices. PHP   /   MySQL   /   Dompdf"/></a>
</p>

<p align="center"><a href="https://github.com/Tusharmasane?tab=repositories">Browse all repositories ↗</a></p>

## `$ sinfo`

<img src="./slurm-lab.svg" width="100%" alt="My VMware lab runs a Slurm controller and two compute nodes with NFS and MUNGE." />

Expand a command for simulated output, or [type commands in my portfolio terminal](https://tusharmasane.github.io/Portfolio/#prompt).

<details>
<summary><code>$ whoami</code></summary>

```yaml
name: Tushar Masane
location: Pune, Maharashtra, India
education: Master of Computer Applications
training: ACC-HPC-AI, C-DAC ACTS Pune
interests: [Linux internals, parallel computing, AI]
```

</details>

<details>
<summary><code>$ sinfo -N</code></summary>

```text
NODELIST     NODES  PARTITION  STATE
compute01        1  compute*   allocated
compute02        1  compute*   allocated
```

In my three-node lab, the head node manages Slurm. The two compute nodes run jobs and share files over NFS.

</details>

<details>
<summary><code>$ squeue -u tushar</code></summary>

```text
JOBID  PARTITION  NAME        USER    ST  NODES  NODELIST
101    compute    heat3d_mpi  tushar   R      2  compute[01-02]
```

The [heat diffusion solver](https://github.com/Tusharmasane/3D_Heat_Diffusion_Solver) splits a 3D grid across MPI processes. Each process updates its interior cells while exchanging boundary values with its neighbors.

</details>

<details>
<summary><code>$ ls ~/projects</code></summary>

- [3-Node HPC Slurm Cluster](https://github.com/Tusharmasane/3-Node-Virtualized-HPC-Slurm-Cluster)
- [3D Heat Diffusion Solver](https://github.com/Tusharmasane/3D_Heat_Diffusion_Solver)
- [Smart Waste Management](https://github.com/Tusharmasane/Smart_Waste_Management_System)
- [OrderKaro](https://github.com/Tusharmasane/Order_Karo_App)
- [ShopCentral](https://github.com/Tusharmasane/ShopCentral---A-Business-Management-System)
- [Portfolio source](https://github.com/Tusharmasane/Portfolio)

</details>

<details>
<summary><code>$ cat contact.txt</code></summary>

[Email](mailto:tushar.masane2001@gmail.com) · [LinkedIn](https://www.linkedin.com/in/tushar-masane/) · [Portfolio](https://tusharmasane.github.io/Portfolio/)

</details>

## `$ module avail`

| Area | Technologies |
| :--- | :--- |
| Languages | C · C++ · Python · Bash · SQL |
| Parallel computing | MPI · OpenMP · mpi4py · Pthreads · Slurm · CUDA basics |
| Systems | Linux · NFS · VMware · Proxmox · OpenStack · Docker · Apptainer |
| Monitoring & automation | Prometheus · Grafana · Loki · Ansible |
| AI & data | OpenVINO · scikit-learn · NumPy · pandas · PostgreSQL · MySQL · Power BI · Tableau |
| Applications | Flask · FastAPI · SQLite · Flutter · Dart · Git |

## `$ cat training.log`

<p align="center">
<a href="https://tusharmasane.github.io/Portfolio/#experience"><img width="49%" src="./tile-cdac.svg" alt="C-DAC ACTS, Pune — High-performance computing and AI training. Linux   /   Parallel computing   /   AI"/></a>
<a href="https://tusharmasane.github.io/Portfolio/#experience"><img width="49%" src="./tile-rudra.svg" alt="PARAM Rudra — Supercomputing practice at two C-DAC sites. C-DAC Delhi   /   C-DAC Pune"/></a>
</p>

## Activity

<img src="https://komarev.com/ghpvc/?username=Tusharmasane&amp;label=Profile%20views&amp;color=0b6470&amp;style=flat-square" alt="Profile view counter"/>

<a href="https://github.com/Tusharmasane?tab=overview"><img src="./activity-3d.svg" width="100%" alt="GitHub contributions, commits, pull requests, longest streak, followers, stars, and primary languages"/></a>

[Daily dashboard](https://github.com/Tusharmasane/Tusharmasane/actions/workflows/profile-metrics.yml) · Taller columns show more contributions. Streaks cover the displayed period. Stars and language counts cover public repositories I own, excluding forks.

<img src="https://raw.githubusercontent.com/Tusharmasane/Tusharmasane/output/github-snake-dark.svg" width="100%" alt="Animated snake crossing my contribution graph" />

<p align="center"><a href="https://tusharmasane.github.io/Portfolio/">Portfolio</a> · <a href="https://www.linkedin.com/in/tushar-masane/">LinkedIn</a> · <a href="mailto:tushar.masane2001@gmail.com">Email</a></p>
