# Piyush Kumar Upadhyay

I build Python tools for AI workflows and web applications. I’m currently working on safe retries for agent actions, search that knows when to abstain, and reproducible model serving.

## Selected projects

| Project | What you can try | Result |
| --- | --- | --- |
| [Approval Ledger](https://github.com/piyushu69/approval-ledger) | Race 32 approval attempts against a SQLite queue. | One decision succeeded in each of 10 runs. |
| [Evidence Search](https://github.com/piyushu69/evidence-search) | Ask a question against a sample handbook and inspect the source. | TF-IDF answered or abstained correctly on 11 of 13 cases. Word overlap scored 8. |
| [Iris Serve](https://github.com/piyushu69/iris-serve) | Run a FastAPI classifier and compare its predictions with the offline model. | All 30 predictions matched. Holdout macro F1 was 0.933. |

Each repository includes a runnable demo, tests and a benchmark. I use Codex to help develop and test these projects.

## Open source

[micrograd · Pull request #138](https://github.com/karpathy/micrograd/pull/138) — Fixed a case where the first neuron consumed the input iterator, leaving the others with only their biases. The regression test checks outputs, gradients and unused inputs.

[AgentsSwarm · Pull request #10](https://github.com/Adi-3108/AgentsSwarm/pull/10) — Updated an approval test to use the route’s database dependency. It checks that a repeated approval returns HTTP 400 and leaves the approval gate and event bus untouched.

## Earlier web projects

[Let's Blog](https://github.com/piyushu69/Lets-Blog) · Angular blog interface<br>
[Issue Management System](https://github.com/piyushu69/Issue_Management_system) · JavaScript issue board<br>
[Resume Builder](https://github.com/piyushu69/Resume-Builder) · HTML and CSS résumé page
