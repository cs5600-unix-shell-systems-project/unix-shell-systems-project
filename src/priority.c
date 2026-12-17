// priority.c
// Priority scheduler, built on a binary max-heap.
// Research Extension, Sprint 4: this file replaces the Sprint 2 linear scan.
//
// How the heap is stored:
//   The jobs live in a plain array, queue->jobs.
//   The best job is always at index 0, the root.
//   For a job at index i:
//     its parent is at (i - 1) / 2
//     its left child is at 2 * i + 1
//     its right child is at 2 * i + 2
//   Heap rule: every parent is "better" than its children.
//
// Cost of each operation, with n jobs in the queue:
//   enqueue: O(log n), one sift-up
//   dequeue: O(log n), one sift-down
//   The old linear scan needed O(n) for each dequeue.

#include "priority.h"

// Return 1 if job a should run before job b, otherwise return 0.
// Rule 1: the higher priority runs first.
// Rule 2: on equal priority, the smaller submission order runs first.
// Every job has a unique submission order, so two jobs never tie.
// This makes the run order fully deterministic.
static int job_is_better(Job a, Job b) {
    if (a.priority > b.priority) {
        return 1;
    }
    if (a.priority == b.priority && a.submission_order < b.submission_order) {
        return 1;
    }
    return 0;
}

// Swap the jobs at index i and index j.
static void swap_jobs(PriorityQueue *queue, int i, int j) {
    Job temp = queue->jobs[i];
    queue->jobs[i] = queue->jobs[j];
    queue->jobs[j] = temp;
}

// Move the job at index i up until its parent is better than it.
// Used after a new job is added at the bottom of the heap.
static void sift_up(PriorityQueue *queue, int i) {
    while (i > 0) {
        int parent = (i - 1) / 2;

        if (job_is_better(queue->jobs[i], queue->jobs[parent]) == 1) {
            swap_jobs(queue, i, parent);   // Child is better: move it up.
            i = parent;
        } else {
            break;                         // Heap rule holds. Stop.
        }
    }
}

// Move the job at index i down until both children are worse than it.
// Used after the root is replaced by the last job.
static void sift_down(PriorityQueue *queue, int i) {
    while (1) {
        int left = 2 * i + 1;
        int right = 2 * i + 2;
        int best = i;   // Index of the best job among i and its children.

        if (left < queue->count && job_is_better(queue->jobs[left], queue->jobs[best]) == 1) {
            best = left;
        }
        if (right < queue->count && job_is_better(queue->jobs[right], queue->jobs[best]) == 1) {
            best = right;
        }

        if (best == i) {
            break;                  // Both children are worse. Stop.
        }

        swap_jobs(queue, i, best);  // Move the better child up.
        i = best;
    }
}

// Set up an empty priority queue before use.
void priority_init(PriorityQueue *queue) {
    queue->count = 0;   // No jobs yet.
}

// Add one job to the queue.
// Returns 1 on success, 0 if the queue is full.
int priority_enqueue(PriorityQueue *queue, Job job) {
    // Check if there is room.
    if (queue->count >= MAX_PRIORITY_JOBS) {
        return 0;   // Queue is full.
    }

    // Step 1: put the new job at the bottom of the heap.
    queue->jobs[queue->count] = job;
    queue->count = queue->count + 1;

    // Step 2: move it up to its correct place.
    sift_up(queue, queue->count - 1);
    return 1;
}

// Remove and return the highest-priority job.
// Ties are broken by submission order: earlier goes first.
// The caller must check priority_is_empty first.
Job priority_dequeue(PriorityQueue *queue) {
    // Step 1: the best job is always at the root.
    Job best_job = queue->jobs[0];

    // Step 2: shrink the heap by one.
    queue->count = queue->count - 1;

    // Step 3: if jobs remain, move the last job to the root,
    // then move it down to its correct place.
    // When the queue is now empty, we skip the move.
    // Otherwise jobs[0] would be copied onto itself, which Valgrind reports.
    if (queue->count > 0) {
        queue->jobs[0] = queue->jobs[queue->count];
        sift_down(queue, 0);
    }

    return best_job;
}

// Check if the queue has no jobs.
// Returns 1 if empty, 0 if it still has jobs.
int priority_is_empty(PriorityQueue *queue) {
    if (queue->count == 0) {
        return 1;   // Empty.
    }
    return 0;       // Still has jobs.
}
