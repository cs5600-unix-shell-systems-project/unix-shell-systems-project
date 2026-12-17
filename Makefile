
CC = gcc
CFLAGS = -Wall -Wextra -std=c11 -g

TARGET = shell
DEMO_TARGET = scheduler-demo

SHELL_SRCS = src/shell.c src/executor.c src/fifo.c src/priority.c src/history.c
DEMO_SRCS = src/scheduler_demo.c src/fifo.c src/priority.c

.PHONY: all test clean

all: $(TARGET)

$(TARGET): $(SHELL_SRCS)
	$(CC) $(CFLAGS) -o $@ $(SHELL_SRCS)

$(DEMO_TARGET): $(DEMO_SRCS)
	$(CC) $(CFLAGS) -o $@ $(DEMO_SRCS)

test:
	$(CC) $(CFLAGS) -o /tmp/test_executor tests/test_executor.c src/executor.c
	/tmp/test_executor
	$(CC) $(CFLAGS) -o /tmp/test_executor_error tests/test_executor_error.c src/executor.c
	/tmp/test_executor_error
	$(CC) $(CFLAGS) -o /tmp/test_pipe_error tests/test_pipe_error.c src/executor.c
	/tmp/test_pipe_error
	$(CC) $(CFLAGS) -Wl,--wrap=fork -o /tmp/test_fork_error tests/test_fork_error.c src/executor.c
	/tmp/test_fork_error
	$(CC) $(CFLAGS) -o /tmp/test_priority tests/test_priority.c src/priority.c
	/tmp/test_priority

clean:
	rm -f $(TARGET) $(DEMO_TARGET)
