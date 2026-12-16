# UNIX Shell with Priority-Based Batch Scheduling

CS 5600 Computer Systems Final Project, based on OSTEP Project G.2.

## Language

This project is written in **C**.

## Build and Run

Build the shell:

    make

Run the shell:

    ./shell

Build and run the scheduler test program:

    make scheduler-demo
    ./scheduler-demo

Run the executor tests:

    make test

Remove build files:

    make clean

## Usage

Interactive mode. Type a command and it runs immediately:

    myshell> ls -l

Batch mode. Submit jobs with a priority from 1 (low) to 3 (high), then run them with a scheduling policy:

    myshell> submit 1 echo low
    myshell> submit 3 echo high
    myshell> run priority

Use `run fifo` to run the same jobs in submission order. Type `exit` to quit. Jobs must be resubmitted before running a new scheduling policy.

cd. Changes the shell's current working directory. With no argument it navigates to $HOME.

    myshell> pwd
    /home/pem2k/code/unix-shell-systems-project
    myshell> cd src
    myshell> pwd
    /home/pem2k/code/unix-shell-systems-project/src

Pipes. Chain commands with `|`, sending the first command's output into the next.

    myshell> seq 1 100 | grep 5 | wc -l
    19

Output Redirection. Send a command's output to a file instead of standard out with `>`.

    myshell> ls -l > listing.txt

Shell History. All commands are captured in a vector; the mapping is viewable with `!!`, and mapped commands can be rerun with `!x`

    myshell> !!
    0: pwd
    1: cd src
    2: pwd
    3: ls -l | grep.c | wc -l
    4: ls -l | grep.c | wc -l
    5: ls -l | grep .c | wc -l
    6: ls | grep .c | wc
    7: ls -l | wc -l
    8: ls | wc -l
    9: ls -l > listing.txt
    myshell> !2
    myshell> pwd
    /home/pem2k/code/unix-shell-systems-project/src

## Team Contribution Tracker

[View Team Contribution Tracker](https://docs.google.com/spreadsheets/d/1VAaoLCXTdNVwtM9zk3o1P9Id3Qjeg_ShEKmaY1Y56eM/edit?usp=sharing)

## Team Members

- Zihan Guo
- Changming Qiu
- Parker McKillop: exempt from Sprint 2 by instructor accommodation
- Rowan Lowden: no longer on the team

## Sprint 4 Deliverables
- [Complete Codebase](/src/): base system plus the research extension, a binary-heap [priority scheduler](src/priority.c)
  - [Tests](/tests/)
  - [Live Demo Script](demo/scheduling_demo.py): runs the same jobs under the FIFO and priority policies
- [Benchmark Results](/benchmarks/): scripts, raw output, and a [README](benchmarks/README.md) explaining how to reproduce the experiments
  - [Summary Results](benchmarks/results/): baseline (Sprint 3) and FIFO and priority (Sprint 4) groups
  - [Raw Trial Data](benchmarks/trials/)
- [Final Paper](docs/final_paper.pdf)
  - [LaTeX Source](docs/final_paper.tex) and [References](docs/references.bib)
- [Cumulative AI Reflection](docs/ai-reflections.md#sprint-4---cumulative-ai-reflection)
- [Updated System Diagrams](docs/architecture/sprint4/)
- [Contribution Tracker](https://docs.google.com/spreadsheets/d/1VAaoLCXTdNVwtM9zk3o1P9Id3Qjeg_ShEKmaY1Y56eM/edit?usp=sharing)

## Sprint 3 Deliverables
- [Base System](/src/)
- [Benchmarks](/benchmarks/)
- [AI Reflections](docs/ai-reflections.md)
- [LaTeX Paper Source](docs/paper-draft.tex)
- [Sprint 3 Draft](docs/paper-draft.pdf)

## Sprint 2 Deliverables

- [Annotated Bibliography](docs/bibliography.md), with the Research Extension Update at the top
- [Glossary](docs/glossary.md)
- [AI Reflections](docs/ai-reflections.md)
- [Sprint 2 Design Note](docs/architecture/sprint2-design-note.md)
- Skeleton code in `src/`

## Sprint 1 Deliverables

- [Research Proposal (PDF)](proposal/Research_Proposal_Sprint1.pdf)
- [Shell Exploration Report](docs/exploration.md) and [screenshots](docs/screenshots/)
- UML Sequence Diagrams:
  - [Basic Command Execution](docs/architecture/diagram1_basic_command.png)
  - [Pipeline Execution](docs/architecture/diagram2_pipeline_execution.png)
  - [Priority-Based Batch Scheduling](docs/architecture/diagram3_priority_batch_scheduling.png)

## Project Structure

- `src/` : shell, executor, and the FIFO and priority schedulers
- `tests/` : executor tests
- `benchmarks/` : workload generator for scheduling experiments
- `docs/` : bibliography, glossary, AI reflections, exploration report, and UML diagrams
- `proposal/` : research proposal

## Open-Source Code

No third-party code is included in this repository. Sources we studied are listed in the bibliography.