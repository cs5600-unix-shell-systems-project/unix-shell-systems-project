# theory.py
# Computes the theoretical waiting and turnaround times for each workload,
# under FIFO order and under priority order.
# The model has zero overhead: each job runs for exactly its sleep duration,
# and the next job starts the moment the previous job ends.
# Waiting time    = job start - batch start
# Turnaround time = job end   - batch start
# Measured minus theoretical = the overhead of the shell and the OS.
#
# Run this script from the repository root.
# Usage:  python3 benchmarks/theory.py
# Output: benchmarks/results/theory.csv

# Workload sizes. These must match run_all.sh.
SIZES = [10, 50, 100]

# Priority levels, from high to low.
PRIORITY_LEVELS = [3, 2, 1]


# Read one workload file.
# Returns a list of jobs. Each job is a list: [id, priority, duration].
def read_workload(size):
    jobs = []
    f = open("benchmarks/workloads/jobs_" + str(size) + ".txt", "r")
    for line in f:
        parts = line.split()
        if len(parts) == 0:
            continue    # Skip empty lines.
        job_id = int(parts[0])
        priority = int(parts[1])
        duration = float(parts[3])
        jobs.append([job_id, priority, duration])
    f.close()
    return jobs


# Put the jobs in priority order.
# Higher priority first. On equal priority, the smaller id first.
# This is the same rule as the binary heap in src/priority.c.
def priority_order(jobs):
    ordered = []
    for level in PRIORITY_LEVELS:
        for job in jobs:          # Jobs are already in id order.
            if job[1] == level:
                ordered.append(job)
    return ordered


# Run the jobs one after another, in the given order.
# Returns a list of results. Each result is a list: [priority, waiting, turnaround].
def simulate(ordered_jobs):
    results = []
    clock = 0.0     # Time since the batch started, in seconds.
    for job in ordered_jobs:
        priority = job[1]
        duration = job[2]
        waiting = clock
        turnaround = clock + duration
        results.append([priority, waiting, turnaround])
        clock = clock + duration
    return results


# Average of a list of numbers. Returns 0 for an empty list.
def average(numbers):
    if len(numbers) == 0:
        return 0.0
    return sum(numbers) / len(numbers)


# Main function: compute all values, print them, and save them to a CSV file.
def main():
    output_file = "benchmarks/results/theory.csv"
    out = open(output_file, "w")
    out.write("size,policy,group,count,avg_waiting,avg_turnaround\n")

    for size in SIZES:
        jobs = read_workload(size)

        for policy in ["fifo", "priority"]:
            # Step 1: pick the run order.
            if policy == "fifo":
                ordered = jobs
            else:
                ordered = priority_order(jobs)

            # Step 2: simulate the run.
            results = simulate(ordered)

            # Step 3: one row per priority level, plus one row for all jobs.
            for group in ["p3", "p2", "p1", "all"]:
                waiting_list = []
                turnaround_list = []
                for result in results:
                    if group == "all" or group == "p" + str(result[0]):
                        waiting_list.append(result[1])
                        turnaround_list.append(result[2])

                avg_w = average(waiting_list)
                avg_t = average(turnaround_list)
                out.write(str(size) + "," + policy + "," + group + "," + str(len(waiting_list))
                          + "," + "{:.4f}".format(avg_w) + "," + "{:.4f}".format(avg_t) + "\n")
                print("jobs " + str(size) + ", " + policy + ", " + group
                      + ": count = " + str(len(waiting_list))
                      + ", avg waiting (s) = " + "{:.4f}".format(avg_w)
                      + ", avg turnaround (s) = " + "{:.4f}".format(avg_t))

    out.close()
    print("Theory written to " + output_file)


# Standard Python pattern: run main only when this script is run directly.
if __name__ == "__main__":
    main()
