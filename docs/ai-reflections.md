# Sprint 2

## Changming Qiu

I used Claude for concept explanation, overall architecture guidance, Git workflow (especially moving the repo from a personal account to an organization structure), and environment troubleshooting.

Claude accelerated my work in several ways. It explained fork, execvp, and waitpid with a clear analogy of a parent cloning itself and the clone becoming the target program, which made process creation click faster than the textbook alone. It also broke the scheduler work into small, ordered steps, so I built job.h, the FIFO and priority schedulers, and the workload generator one piece at a time instead of all at once. When my VM lost DNS resolution, Claude helped trace the cause to a network switch from a phone hotspot to home WiFi, where the VM kept the old DNS.

Claude was not always right. At one point it miscounted the commits in my pull request and told me a commit was missing, which sent me to verify something that was actually fine. This reminded me to confirm claims against the real state myself.

## Zihan Guo

I used ChatGPT during Sprint 2 to help understand UNIX process management, plan the implementation of the interactive shell, troubleshoot errors, and design tests. I used it as a learning and debugging assistant while implementing the REPL loop, command parsing, and the executor using `fork()`, `execvp()`, and `waitpid()`.

ChatGPT helped me work faster by breaking the shell implementation into smaller tasks. One useful example was integrating batch job submission with the FIFO and priority schedulers. It helped me think through how to preserve command arguments, validate user input, and test execution order. I also learned how to use AddressSanitizer to check for memory errors and verified the shell with different priorities, invalid commands, and input limits.

However, AI assistance still required careful verification. During development, a typo in the input-handling code caused a compilation problem, and I had to correct it and rebuild the program. This experience reminded me that AI-generated suggestions are not automatically reliable. I learned to verify changes through compilation, testing, and reviewing the actual program output.

# Sprint 3

## Changming Qiu

I used Claude as my main AI tool in Sprint 3.

Where it helped: It turned the Sprint 3 rubric into a gap analysis and a task split for our team. It helped me design the benchmark rig. The key idea was to measure each job from outside the shell, with a wrapper script that logs its own timestamps. It drafted the benchmark scripts, the README, and my paper sections. I ran every script, checked each output, and verified the numbers by hand. It also caught a real problem: our LaTeX table rounded small standard deviations to zero.

Where it fell short: It gave me a Mac file path when I was working on the VM. It assumed Parker would share the LXC device, but he had sent a user invite, so the setup steps changed. Twice it predicted the wrong output for a check command. It also suggested extra work, such as a Piazza post and a second experiment, that our sprint did not need. I learned to check each suggestion against the rubric and the real output before acting on it.

## Parker McKillop

As I rejoined the project group for this sprint, I used Claude Opus 5.5 to catch myself up on the project, I had it break out each files responsibilities, and reviewed the code, matching it up with those responsibilities so I understood each part of the project.

Additionally, I used claude to help identify the relevant system calls and structures that I'd have to work with to set up cd. It did fall short in that it suggested I include the cd command as files external to shell.c. I didn't disagree with this in principle, but because our built ins live in shell.c, and it can be statically scoped, I didn't think it made sense to separate it into its own module. I also used it to help me understand the process of mocking the failed fork used in `test_fork_error.c`

## Zihan Guo

During Sprint 3, I used ChatGPT mainly to better understand UNIX shell concepts and troubleshoot problems during development. It helped me understand how system calls such as fork(), pipe(), dup2(), and waitpid() work together when executing pipelines and managing child processes.

One challenge was extending our initial two-command pipeline implementation to support multiple commands. ChatGPT helped me analyze the problem, understand the necessary changes to process communication, and identify useful test cases. I tested three-stage and four-stage pipelines, output redirection, and invalid command syntax. I also ran regression tests to make sure the existing executor and scheduling features still worked.

I also used AI to help organize technical explanations and improve the structure of my sections in our IEEE paper. I checked the references and verified the final formatting in Overleaf.

The main lesson I learned was that AI can be useful for understanding unfamiliar concepts and troubleshooting, but its suggestions still need to be checked against project requirements and actual test results.

# Sprint 4 - Cumulative AI Reflection

## Zihan Guo

Throughout this project, I used ChatGPT to assist with learning, system design, implementation, debugging, testing, and technical writing. As the project progressed, I became more aware of both the benefits and limitations of AI-assisted software development.

Sprint 1 focused on project planning, exploring existing UNIX shells, defining our research objectives, and designing the initial system architecture. This planning stage established the foundation for our later implementation.

During Sprint 2, ChatGPT helped me understand UNIX process management and develop the interactive shell. It provided explanations, code suggestions, and implementation steps for the REPL, command parsing, and process execution using `fork()`, `execvp()`, and `waitpid()`. It also helped me integrate batch job submission with the FIFO and priority schedulers. I verified the implementation through compilation, functional testing, and AddressSanitizer.

During Sprint 3, I used ChatGPT to help implement output redirection and extend our pipeline from two commands to multiple stages. Understanding how file descriptors and child processes interact was particularly challenging. AI helped me break down these problems and identify test cases. I ran functional and regression tests to verify the implementation rather than relying only on AI-generated explanations.

During Sprint 4, I used ChatGPT to improve technical writing, understand the binary heap implementation, generate updated PlantUML sequence diagrams, and integrate them into our IEEE paper. However, some AI suggestions did not work as expected. For example, the initial LaTeX code separated appendix headings from their figures, creating unnecessary pages. I checked the compiled document and worked through the problem until the layout was corrected.

My biggest lesson is that AI can improve development efficiency, but it cannot replace independent technical judgment. Earlier in the project, I relied more heavily on AI for implementation guidance. Over time, I learned to evaluate its suggestions against actual source code, terminal output, test results, and project requirements. In future projects, I would continue using AI as a development assistant while verifying its output incrementally and maintaining responsibility for the final implementation.
