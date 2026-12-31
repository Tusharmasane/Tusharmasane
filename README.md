<div align="center">
  <img src="./profile-header.svg" width="100%" alt="Tushar Masane — High-performance computing, AI and Linux systems. Pune, India." />
  <br><br>
  <a href="https://tusharmasane.github.io/Portfolio/"><strong>Portfolio ↗</strong></a>
  &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/tushar-masane/">LinkedIn</a>
  &nbsp; · &nbsp;
  <a href="mailto:tushar.masane2001@gmail.com">Email</a>
  &nbsp; · &nbsp;
  <a href="https://github.com/Tusharmasane?tab=repositories">Repositories</a>
</div>

## About me

I’m Tushar, an HPC-AI fellow at C-DAC India. I like taking a parallel program from a single Linux machine to a cluster and figuring out where the time goes. My projects cover Slurm scheduling, MPI communication, and monitoring across local and cloud systems.

I’ve had hands-on practice with **PARAM Rudra** at C-DAC Pune and C-DAC Delhi. I’m based in Pune and looking for entry-level roles in HPC-AI and Linux systems engineering.

## Interactive terminal

<img src="./slurm.svg" width="100%" alt="Simulated Slurm job. A heat diffusion job moves from queued to running on two compute nodes, then completes." />

Expand a command to see its simulated output, or [open the portfolio terminal](https://tusharmasane.github.io/Portfolio/) to type commands.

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

## Selected projects

| Project | What I worked on |
| :--- | :--- |
| [**3-Node HPC Slurm Cluster**](https://github.com/Tusharmasane/3-Node-Virtualized-HPC-Slurm-Cluster) | Configured three Ubuntu VMs with Slurm scheduling, MUNGE authentication, and shared NFS storage. |
| [**3D Heat Diffusion Solver**](https://github.com/Tusharmasane/3D_Heat_Diffusion_Solver) | Implemented a parallel finite-difference solver in C++17 with OpenMPI and Slurm. |
| [**Hybrid Cluster Monitoring**](https://tusharmasane.github.io/Portfolio/#projects) | Worked with a team to monitor local and cloud nodes, automate routine repairs, and require approval for higher-risk changes. |
| [**Smart Waste Management**](https://github.com/Tusharmasane/Smart_Waste_Management_System) | Built a Flask dashboard to map 50 simulated bins across five Nagpur zones, flag overflows, and forecast fill levels. |
| [**OrderKaro**](https://github.com/Tusharmasane/Order_Karo_App) | Built a Flutter food ordering app with phone login, menu filters, a cart, and checkout. |
| [**ShopCentral**](https://github.com/Tusharmasane/ShopCentral---A-Business-Management-System) | Built a PHP and MySQL app for tracking sales, managing inventory, and printing GST invoices. |

## Tools I use

| Area | Technologies |
| :--- | :--- |
| Languages | C · C++ · Python · Bash · SQL |
| Parallel computing | MPI · OpenMP · mpi4py · Pthreads · Slurm · CUDA basics |
| Systems | Linux · NFS · VMware · Proxmox · OpenStack · Docker · Apptainer |
| Monitoring & automation | Prometheus · Grafana · Loki · Ansible |
| AI & data | OpenVINO · scikit-learn · NumPy · pandas · PostgreSQL · MySQL · Power BI · Tableau |
| Applications | Flask · FastAPI · SQLite · Flutter · Dart · Git |

<details>
<summary><strong>GitHub activity</strong></summary>

<img src="https://github-readme-activity-graph.vercel.app/graph?username=Tusharmasane&amp;bg_color=000000&amp;color=cccccc&amp;line=ffffff&amp;point=aaaaaa&amp;area=true&amp;area_color=444444&amp;hide_border=true&amp;hide_title=true" width="100%" alt="Recent GitHub contributions" />

[View my contribution history](https://github.com/Tusharmasane?tab=overview) · [Browse my public repositories](https://github.com/Tusharmasane?tab=repositories)

</details>
