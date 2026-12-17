# compare_table.py
# Puts the three experiment groups side by side in one LaTeX table.
# Groups: baseline (Sprint 3), fifo, and priority (Research Extension).
# Run this script from the repository root, after summarize.py ran for all three groups.
# Usage:   python3 benchmarks/compare_table.py
# Input:   benchmarks/results/<group>_summary.csv for each group
# Output:  benchmarks/results/comparison_table.tex

import csv    # Read CSV files.

# Workload sizes. These must match run_all.sh.
SIZES = [10, 50, 100]

# The groups, in the order they appear in the table.
# Each group has two parts: the file prefix and the name shown in the table.
GROUPS = [
    ("baseline", "Baseline"),
    ("fifo", "FIFO"),
    ("priority", "Priority"),
]

# Table columns. Same meaning as in make_table.py:
#   metric name, column title, scale factor, decimal places
COLUMNS = [
    ("total_time", "Total (s)", 1, 4),
    ("avg_waiting_p3", "Wait, high (s)", 1, 4),
    ("avg_waiting_p2", "Wait, medium (s)", 1, 4),
    ("avg_waiting_p1", "Wait, low (s)", 1, 4),
    ("avg_waiting", "Wait, all (s)", 1, 4),
    ("overhead_per_job", "Overhead/job (ms)", 1000, 2),
]


# Read one summary file into a dictionary.
# The key is (size, metric). The value is (mean, std).
def read_summary(prefix):
    data = {}
    f = open("benchmarks/results/" + prefix + "_summary.csv", "r")
    reader = csv.DictReader(f)
    for row in reader:
        key = (int(row["size"]), row["metric"])
        data[key] = (float(row["mean"]), float(row["std"]))
    f.close()
    return data


# Main function: read all summaries and write the comparison table.
def main():
    # Step 1: read the summary of every group.
    all_data = {}
    for prefix, name in GROUPS:
        all_data[prefix] = read_summary(prefix)

    # Step 2: build the table line by line.
    lines = []
    lines.append("\\begin{table*}[t]")
    lines.append("\\centering")
    lines.append("\\footnotesize")    # Smaller font, so the wide table fits the page.
    lines.append("\\caption{Baseline, FIFO, and priority groups side by side. "
                 "Values are mean $\\pm$ standard deviation over five trials.}")
    lines.append("\\label{tab:comparison}")

    # Two text columns (jobs, group), plus one for each metric.
    column_format = "|c|l|"
    for column in COLUMNS:
        column_format = column_format + "c|"
    lines.append("\\begin{tabular}{" + column_format + "}")
    lines.append("\\hline")

    # The header row.
    header = "Jobs & Group"
    for metric, title, scale, decimals in COLUMNS:
        header = header + " & " + title
    lines.append(header + " \\\\")
    lines.append("\\hline")

    # Step 3: one block per size, one row per group.
    for size in SIZES:
        for prefix, name in GROUPS:
            row_text = str(size) + " & " + name
            for metric, title, scale, decimals in COLUMNS:
                mean, std = all_data[prefix][(size, metric)]
                number_format = "{:." + str(decimals) + "f}"
                cell = number_format.format(mean * scale) + " $\\pm$ " + number_format.format(std * scale)
                row_text = row_text + " & " + cell
            lines.append(row_text + " \\\\")
        lines.append("\\hline")    # A line after each size block.

    lines.append("\\end{tabular}")
    lines.append("\\end{table*}")

    # Step 4: write all lines to the output file.
    output_file = "benchmarks/results/comparison_table.tex"
    f = open(output_file, "w")
    for line in lines:
        f.write(line + "\n")
    f.close()
    print("Table written to " + output_file)


# Standard Python pattern: run main only when this script is run directly.
if __name__ == "__main__":
    main()
