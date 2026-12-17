// test_priority.c
// Tests the binary heap in src/priority.c.
// Each test checks one rule. The program exits with 1 if any test fails.

#include <stdio.h>
#include <stdlib.h>
#include "../src/priority.h"

// Count of failed checks.
static int failures = 0;

// Build a fake job. argv stays empty because the queue never runs jobs.
static Job make_job(int id, int priority, int order) {
    Job job;
    job.id = id;
    job.priority = priority;
    job.submission_order = order;
    job.argv[0] = NULL;
    return job;
}

// Print PASS or FAIL for one check.
static void check(int condition, const char *name) {
    if (condition) {
        printf("PASS: %s\n", name);
    } else {
        printf("FAIL: %s\n", name);
        failures = failures + 1;
    }
}

// Test 1: jobs come out from high priority to low priority.
static void test_priority_order(void) {
    PriorityQueue queue;
    priority_init(&queue);

    priority_enqueue(&queue, make_job(1, 1, 1));   // low
    priority_enqueue(&queue, make_job(2, 3, 2));   // high
    priority_enqueue(&queue, make_job(3, 2, 3));   // medium

    int first = priority_dequeue(&queue).id;
    int second = priority_dequeue(&queue).id;
    int third = priority_dequeue(&queue).id;

    check(first == 2 && second == 3 && third == 1, "high, medium, low order");
}

// Test 2: on equal priority, the earlier job comes out first.
static void test_tie_break(void) {
    PriorityQueue queue;
    priority_init(&queue);

    int i;
    for (i = 1; i <= 5; i++) {
        priority_enqueue(&queue, make_job(i, 2, i));   // All priority 2.
    }

    int in_order = 1;
    for (i = 1; i <= 5; i++) {
        Job job = priority_dequeue(&queue);
        if (job.id != i) {
            in_order = 0;
        }
    }
    check(in_order, "equal priority keeps submission order");
}

// Test 3: a full queue rejects one more job.
static void test_full_queue(void) {
    PriorityQueue queue;
    priority_init(&queue);

    int i;
    int all_added = 1;
    for (i = 1; i <= MAX_PRIORITY_JOBS; i++) {
        if (priority_enqueue(&queue, make_job(i, 1, i)) == 0) {
            all_added = 0;
        }
    }
    int extra = priority_enqueue(&queue, make_job(999, 3, 999));

    check(all_added == 1 && extra == 0, "full queue rejects an extra job");
}

// Test 4: 100 jobs with random priorities.
// Every job must come out exactly once, in the correct order.
static void test_many_jobs(void) {
    PriorityQueue queue;
    priority_init(&queue);
    srand(42);   // Fixed seed, so the test is repeatable.

    int n = 100;
    int i;
    for (i = 1; i <= n; i++) {
        int priority = rand() % 3 + 1;   // 1, 2, or 3
        priority_enqueue(&queue, make_job(i, priority, i));
    }

    int order_ok = 1;
    Job previous = priority_dequeue(&queue);
    int count = 1;

    while (priority_is_empty(&queue) == 0) {
        Job current = priority_dequeue(&queue);
        count = count + 1;

        // The previous job must have a higher priority,
        // or the same priority and an earlier submission order.
        if (current.priority > previous.priority) {
            order_ok = 0;
        }
        if (current.priority == previous.priority
            && current.submission_order < previous.submission_order) {
            order_ok = 0;
        }
        previous = current;
    }

    check(count == n, "100 jobs: every job comes out once");
    check(order_ok == 1, "100 jobs: correct order");
}

int main(void) {
    test_priority_order();
    test_tie_break();
    test_full_queue();
    test_many_jobs();

    if (failures > 0) {
        printf("%d test(s) failed\n", failures);
        return 1;
    }
    printf("All priority queue tests passed\n");
    return 0;
}
