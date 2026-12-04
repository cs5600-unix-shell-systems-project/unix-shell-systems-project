# make_batch.py
# Converts a workload file into a batch file for the shell.
# Input line format:  id priority sleep duration
#
# The batch file depends on the mode:
#   direct   (default, Sprint 3 baseline)
#            one line per job: benchmarks/job.sh id priority duration log_file
#            The shell runs the lines one by one, in file order.
#   fifo     one "submit" line per job, then "run fifo"
#            The shell queues the jobs and runs them in FIFO order.
#   priority one "submit" line per job, then "run priority"
#            The shell queues the jobs and runs them in priority order.
#
# Usage:   python3 make_batch.py <workload_file> <log_file> <batch_file> [mode]
# Example: python3 benchmarks/make_batch.py benchmarks/workloads/jobs_10.txt benchmarks/trials/log.csv /tmp/batch.txt priority

import sys    # Read command-line arguments.

# The modes this script accepts.
MODES = ["direct", "fifo", "priority"]


# Main function: read the workload and write the batch file.
def main():
    # Step 1: check that we got enough arguments.
    # sys.argv[0] is the script name itself, so we need 4 or 5 in total.
    if len(sys.argv) != 4 and len(sys.argv) != 5:
        print("Usage: python3 make_batch.py <workload_file> <log_file> <batch_file> [mode]")
        return

    # Step 2: read the arguments.
    workload_file = sys.argv[1]    # The workload file to read.
    log_file = sys.argv[2]         # Where job.sh will write its timestamps.
    batch_file = sys.argv[3]       # Where to write the batch file.

    # The mode is optional. Without it, we keep the Sprint 3 format.
    mode = "direct"
    if len(sys.argv) == 5:
        mode = sys.argv[4]

    if mode not in MODES:
        print("Error: mode must be direct, fifo, or priority")
        sys.exit(1)

    # Step 3: open both files.
    input_file = open(workload_file, "r")
    output_file = open(batch_file, "w")

    # Step 4: convert the lines one by one.
    line_count = 0
    for line in input_file:
        # Remove the newline and spaces at both ends.
        line = line.strip()

        # Skip empty lines.
        if line == "":
            continue

        # Split the line into words.
        # Example: "1 3 sleep 0.1" becomes ["1", "3", "sleep", "0.1"]
        parts = line.split()
        job_id = parts[0]
        priority = parts[1]
        duration = parts[3]

        # Build one batch line that calls job.sh.
        new_line = "benchmarks/job.sh " + job_id + " " + priority + " " + duration + " " + log_file

        # In fifo and priority mode, the shell must queue the job first.
        # The shell reads the priority from the first word after "submit".
        if mode != "direct":
            new_line = "submit " + priority + " " + new_line

        output_file.write(new_line + "\n")
        line_count = line_count + 1

    # Step 5: in fifo and priority mode, tell the shell to run the queue.
    if mode != "direct":
        output_file.write("run " + mode + "\n")

    # Step 6: close both files.
    input_file.close()
    output_file.close()

    # Print a short confirmation.
    print("Converted " + str(line_count) + " jobs in " + mode + " mode, written to " + batch_file)


# Standard Python pattern: run main only when this script is run directly.
if __name__ == "__main__":
    main()
