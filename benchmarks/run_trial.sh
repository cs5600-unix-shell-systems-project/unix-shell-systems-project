#!/bin/bash
# run_trial.sh
# Runs one trial of a workload on the shell.
# Run this script from the repository root.
# Usage:   benchmarks/run_trial.sh <workload_file> <trial_name> [mode]
# Example: benchmarks/run_trial.sh benchmarks/workloads/jobs_10.txt priority_jobs10_trial1 priority
# mode is direct (default, Sprint 3 baseline), fifo, or priority.
# See make_batch.py for what each mode does.
# Output files:
#   benchmarks/trials/<trial_name>_jobs.csv   one line per job
#   benchmarks/trials/<trial_name>_batch.csv  batch start and end time

# Step 1: check that we got 2 or 3 arguments.
if [ $# -ne 2 ] && [ $# -ne 3 ]; then
    echo "Usage: benchmarks/run_trial.sh <workload_file> <trial_name> [mode]"
    exit 1
fi

# Step 2: check that we are in the repository root.
if [ ! -x ./shell ]; then
    echo "Error: ./shell not found. Run this script from the repository root."
    exit 1
fi

# Step 3: read the arguments and build the file names.
workload_file=$1
trial_name=$2
mode=${3:-direct}    # Use direct when no mode is given.
jobs_log=benchmarks/trials/${trial_name}_jobs.csv
batch_log=benchmarks/trials/${trial_name}_batch.csv
batch_file=/tmp/${trial_name}_batch.txt

# Step 4: make sure the output directory exists.
mkdir -p benchmarks/trials

# Step 5: write the CSV header lines.
# This also clears old results that have the same trial name.
echo "id,priority,duration,start,end" > "$jobs_log"
echo "batch_start,batch_end" > "$batch_log"

# Step 6: convert the workload into a batch file for the shell.
# Stop if the mode is not valid.
if ! python3 benchmarks/make_batch.py "$workload_file" "$jobs_log" "$batch_file" "$mode" > /dev/null; then
    echo "Error: make_batch.py failed. Check the mode: $mode"
    exit 1
fi

# Step 7: record the batch start time.
# All jobs arrive at this moment.
batch_start=$(date +%s.%N)

# Step 8: run the shell on the batch file.
# Throw away the shell output. The jobs write their own timestamps.
./shell < "$batch_file" > /dev/null

# Step 9: record the batch end time.
batch_end=$(date +%s.%N)

# Step 10: save the batch start and end time.
echo "$batch_start,$batch_end" >> "$batch_log"

echo "Trial $trial_name done."
