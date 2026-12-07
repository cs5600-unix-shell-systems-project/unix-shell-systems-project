#!/bin/bash
# run_all.sh
# Runs every workload size several times for one experiment group.
# Run this script from the repository root.
# Usage: benchmarks/run_all.sh [group]
#
# Experiment groups:
#   baseline (default) Sprint 3 base shell. Jobs are plain batch lines, run in file order.
#   fifo               Jobs go through "submit" and "run fifo".
#   priority           Jobs go through "submit" and "run priority". This is the Research Extension.
# The group name is also the prefix of every trial name.

# Step 1: check that we are in the repository root.
if [ ! -x ./shell ]; then
    echo "Error: ./shell not found. Run this script from the repository root."
    exit 1
fi

# Step 2: read the group and pick the batch mode for it.
group=${1:-baseline}    # Use baseline when no group is given.

if [ "$group" = "baseline" ]; then
    mode=direct
elif [ "$group" = "fifo" ]; then
    mode=fifo
elif [ "$group" = "priority" ]; then
    mode=priority
else
    echo "Error: group must be baseline, fifo, or priority"
    exit 1
fi

# Step 3: protect old raw data.
# Stop if this group already has trial files, so a new run never overwrites them.
# Example: the Sprint 3 baseline data must stay as it is.
if ls benchmarks/trials/${group}_jobs*_trial*_jobs.csv > /dev/null 2>&1; then
    echo "Error: benchmarks/trials/ already has data for group: $group"
    echo "Move or delete those files first if you really want to run this group again."
    exit 1
fi

# Step 4: experiment settings.
# sizes  = the number of jobs in each workload
# trials = how many times we run each workload
sizes="10 50 100"
trials=5

# Step 5: save the run conditions, so others can check and repeat the run.
mkdir -p benchmarks/results
info_file=benchmarks/results/${group}_run_info.txt
echo "Group: $group (batch mode: $mode)" > "$info_file"
echo "Date: $(date)" >> "$info_file"
echo "Commit: $(git rev-parse --short HEAD 2>/dev/null)" >> "$info_file"
echo "Host: $(hostname)" >> "$info_file"
echo "Kernel: $(uname -r)" >> "$info_file"
echo "Sizes: $sizes, trials per size: $trials" >> "$info_file"

# Step 6: run every size, and every trial for that size.
for size in $sizes; do
    workload_file=benchmarks/workloads/jobs_${size}.txt

    trial=1
    while [ $trial -le $trials ]; do
        trial_name=${group}_jobs${size}_trial${trial}
        benchmarks/run_trial.sh "$workload_file" "$trial_name" "$mode"
        trial=$((trial + 1))
    done
done

echo "All trials done for group: $group"
