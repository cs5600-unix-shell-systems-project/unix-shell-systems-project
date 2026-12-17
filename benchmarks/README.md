# Benchmarks

This directory contains the benchmark rig for our shell.
The rig treats the shell as a black box.
It feeds a batch file to the shell and measures each job from outside.

## Files

| File | Purpose |
|---|---|
| `generate_workload.py` | Generates a workload file. Each line is `id priority sleep duration`. The random seed is fixed to 42. |
| `make_batch.py` | Converts a workload file into a batch file. The mode is `direct`, `fifo`, or `priority`. |
| `job.sh` | A test job. It sleeps for the given duration and logs its own start and end time. |
| `run_trial.sh` | Runs one trial and saves the raw data. |
| `run_all.sh` | Runs all workload sizes, 5 trials each, for one experiment group. |
| `analyze_trial.py` | Computes the metrics of one trial. |
| `summarize.py` | Combines all trials into a summary table with mean, std, min, and max. |
| `make_table.py` | Turns the summary into a LaTeX table for the paper. |
| `compare_table.py` | Puts the three groups side by side in one LaTeX table. |
| `workloads/` | Fixed workload files with 10, 50, and 100 jobs. |
| `trials/` | Raw data. Two CSV files per trial. |
| `results/` | Summary tables. |

## How to Run

Run all commands from the repository root.

1. Build the shell:

```bash
make
```

2. Run all trials for one group. Each group takes about 4 minutes.
The group is `baseline`, `fifo`, or `priority`. See Experiment Groups below.

```bash
benchmarks/run_all.sh priority
```

The script stops if the group already has raw data in `trials/`.
This protects the official data from being overwritten.

3. Compute the summary of the group:

```bash
python3 benchmarks/summarize.py priority
```

The summary is written to `benchmarks/results/priority_summary.csv`.

4. Make the LaTeX table of the group:

```bash
python3 benchmarks/make_table.py priority
```

The table is written to `benchmarks/results/priority_table.tex`.

5. After all three groups have a summary, make the comparison table:

```bash
python3 benchmarks/compare_table.py
```

The table is written to `benchmarks/results/comparison_table.tex`.

To look at one trial only:

```bash
python3 benchmarks/analyze_trial.py baseline_jobs10_trial1
```

## What We Measure

All jobs in a batch arrive at the same time.
The arrival time is the batch start time.
`run_trial.sh` records it before the shell starts.

| Metric | Definition |
|---|---|
| Waiting time | Job start time minus arrival time |
| Turnaround time | Job end time minus arrival time |
| Total batch time | Batch end time minus batch start time |
| Completion order | The order in which jobs finish |
| Overhead per job | Total batch time minus the sum of job durations, divided by the number of jobs |

We report each metric for all jobs and for each priority level.
Priority 3 is high, 2 is medium, and 1 is low.

## Experiment Groups

| Group | Batch mode | What the shell does |
|---|---|---|
| `baseline` | `direct` | Sprint 3 base shell. Each job is a plain batch line. The shell runs the lines in file order. |
| `fifo` | `fifo` | Each job is a `submit` line. The last line is `run fifo`. The shell queues the jobs and runs them in FIFO order. |
| `priority` | `priority` | Each job is a `submit` line. The last line is `run priority`. The shell runs the jobs from a binary max-heap. This is the Research Extension. |

The main comparison is `fifo` against `priority`.
Both groups use the same path through the shell. Only the scheduling policy differs.
The comparison of `baseline` against `fifo` shows the cost of the submit path itself.

## Experiment Design

- Independent variables: the experiment group, and the number of jobs. We use 10, 50, and 100 jobs.
- Dependent variables: waiting time, turnaround time, and total batch time.
- Controlled variables: the same workload files, the same job durations, the same machine.
- Trials: 5 per workload size. We report the mean and the sample standard deviation.
- Job durations: 0.1, 0.3, and 0.5 seconds. These model short, medium, and long jobs.

## Raw Data Format

Each trial writes two files to `trials/`.

`<trial_name>_jobs.csv` has one line per job:

```text
id,priority,duration,start,end
```

`<trial_name>_batch.csv` has one line per trial:

```text
batch_start,batch_end
```

All times are Unix timestamps in seconds, with nanosecond precision.

## Measurement Overhead

Each job starts `date` twice and `sleep` once.
This adds a few milliseconds to every job.
The overhead is the same for every job and every experiment group.
So it does not change the comparison between groups.

## Environment

All official trials run in a dedicated LXC container.

| Item | Value |
|---|---|
| Host | Proxmox VE |
| Container OS | Ubuntu 24.10 |
| Kernel | 6.8.12-4-pve, shared with the host |
| Host CPU | Intel Xeon E3-1230 v5 @ 3.40GHz, 4 cores, 8 threads |
| CPUs available to the container | 4 logical CPUs, no CPU quota |
| Memory visible to the container | 15 GiB |
| Compiler | gcc 14.2.0, GNU Make 4.3 |
| Python | 3.12.7 |

During each official run, the host runs only this container.

## Official Baseline

The Sprint 3 baseline ran on commit `2d48639` on Nov 22, 2026.
Raw data is in `trials/`.
The summary, the LaTeX table, and the run record are in `results/`.
See `results/baseline_run_info.txt` for the exact run conditions.

## Sprint 4

The same rig, on the same LXC container, measures the `fifo` and `priority` groups.
Trial names use the group name as the prefix.
Each group writes its run conditions to `results/<group>_run_info.txt`.
