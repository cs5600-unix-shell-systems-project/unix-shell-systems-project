#!/usr/bin/env python3
"""Scripted live demo: FIFO vs. priority scheduling in myshell.

Starts the real ./shell inside a pseudo-terminal and "types" commands into
it, so the audience sees the actual prompt, the typed commands, and the
shell's real output.

    python3 demo/scheduling_demo.py            # runs straight through
    python3 demo/scheduling_demo.py --step     # waits for Enter between phases
    python3 demo/scheduling_demo.py --speed 2  # type twice as fast

Notes on the shell's batch mode that shaped this script:
  * `submit` always requires a priority (1-3), so the FIFO round submits
    every job at priority 1 ("no priority").
  * `submit` splits on spaces and does not parse pipes or quotes, so the
    jobs are plain commands.
"""

import argparse
import os
import pty
import select
import signal
import subprocess
import sys
import time

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHELL_PATH = os.path.join(REPO_ROOT, "shell")
PROMPT = b"myshell> "

# The three jobs, in submission order: (priority for the priority round, command).
JOBS = [
    (1, "echo 1"),
    (2, "echo 2"),
    (3, "echo 3"),
]

BOLD_CYAN = "\033[1;36m"
DIM = "\033[2m"
RESET = "\033[0m"


class ShellDriver:
    def __init__(self, type_delay, step):
        self.type_delay = type_delay
        self.step = step
        self.pid, self.fd = pty.fork()
        if self.pid == 0:  # child: become the shell
            os.chdir(REPO_ROOT)
            os.execv(SHELL_PATH, [SHELL_PATH])

    def _read(self, timeout):
        ready, _, _ = select.select([self.fd], [], [], timeout)
        if not ready:
            return b""
        try:
            return os.read(self.fd, 4096)
        except OSError:  # shell exited
            return b""

    def _out(self, data):
        sys.stdout.buffer.write(data)
        sys.stdout.flush()

    def wait_for_prompt(self, timeout=10.0):
        """Show shell output up to the next prompt, holding the prompt back
        so a banner can be printed before it."""
        buf = b""
        deadline = time.time() + timeout
        while not buf.endswith(PROMPT):
            if time.time() > deadline:
                self._out(buf)
                sys.exit("\n[demo] timed out waiting for the shell prompt")
            buf += self._read(0.1)
        self._out(buf[: -len(PROMPT)])

    def type_command(self, command, pause_after=0.6):
        """Show the prompt, type the command character by character, and
        stream its output until the next prompt."""
        self._out(PROMPT)
        time.sleep(0.25)
        for ch in command:
            os.write(self.fd, ch.encode())
            self._out(self._read(self.type_delay))  # pty echoes typed chars
            time.sleep(self.type_delay)
        os.write(self.fd, b"\n")
        self.wait_for_prompt()
        time.sleep(pause_after)

    def type_exit(self):
        """Type the real `exit` command and wait for the shell to quit."""
        self._out(PROMPT)
        time.sleep(0.25)
        for ch in "exit\n":
            os.write(self.fd, ch.encode())
            self._out(self._read(self.type_delay))
            time.sleep(self.type_delay)
        while True:
            data = self._read(0.5)
            if not data:
                break
            self._out(data)

    def banner(self, title, subtitle=""):
        if self.step:
            self._out(f"{DIM}[press Enter]{RESET}".encode())
            input()
            self._out(b"\033[1A\r\033[K")  # erase the hint line
        line = "─" * 60
        text = f"\n{BOLD_CYAN}{line}\n  {title}\n"
        if subtitle:
            text += f"{RESET}{DIM}  {subtitle}{BOLD_CYAN}\n"
        text += f"{line}{RESET}\n"
        self._out(text.encode())
        time.sleep(0.8)

    def close(self):
        try:
            os.kill(self.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
        os.waitpid(self.pid, 0)


def build_shell():
    if not os.path.exists(SHELL_PATH):
        print("[demo] building ./shell ...")
        subprocess.run(["make", "-C", REPO_ROOT], check=True,
                       stdout=subprocess.DEVNULL)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--step", action="store_true",
                        help="wait for Enter before each phase")
    parser.add_argument("--speed", type=float, default=1.0,
                        help="typing speed multiplier (default 1.0)")
    args = parser.parse_args()

    build_shell()
    os.system("clear")

    shell = ShellDriver(type_delay=0.035 / args.speed, step=args.step)
    try:
        shell.wait_for_prompt()

        shell.banner("FIFO")
        for _, command in JOBS:
            shell.type_command(f"submit 1 {command}", pause_after=0.3)
        shell.type_command("run fifo", pause_after=1.5)

        shell.banner("Priority")
        for priority, command in JOBS:
            shell.type_command(f"submit {priority} {command}", pause_after=0.3)
        shell.type_command("run priority", pause_after=1.5)

        shell.type_exit()
    except KeyboardInterrupt:
        print("\n[demo] interrupted")
    finally:
        shell.close()


if __name__ == "__main__":
    main()
