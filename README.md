# Piyush Upadhyay

I build Python tools for AI workflows. I like starting with a failure I can reproduce, then writing a test that would catch it next time.

## Open source

**[micrograd · PR #138](https://github.com/karpathy/micrograd/pull/138)**

Two neurons with the same weights gave different results when they shared an iterator. The first consumed the inputs. My proposed fix shares just the values the layer needs. [The regression test](https://github.com/piyushu69/micrograd/blob/fix/layer-iterator-input/test/test_nn.py) checks both outputs, the input gradients and the next unused value.

**[AgentsSwarm · PR #10](https://github.com/Adi-3108/AgentsSwarm/pull/10)**

The original approval test failed before it reached the route. I passed the database dependency directly and [checked that a repeated approval](https://github.com/piyushu69/AgentsSwarm/blob/workstream/4a-approval-test/backend/tests/unit/test_m4_approval_gate.py) returns HTTP 400 without releasing the gate or creating an event bus.

## Projects you can run locally

| Project | Question | What I measured |
| --- | --- | --- |
| [Approval Ledger](https://github.com/piyushu69/approval-ledger) | What happens when eight workers try to approve the same request? | One successful decision per run across ten batches of 32 attempts on eight threads. |
| [Evidence Search](https://github.com/piyushu69/evidence-search) | When should search decline to answer? | TF-IDF picked the right source or abstained in 11 of 13 cases. Raw word overlap got 8. |
| [Iris Serve](https://github.com/piyushu69/iris-serve) | Does an API preserve the model’s predictions? | All 30 holdout responses matched offline predictions. Macro F1 was 0.933. |

[Daily tests and benchmarks](https://github.com/piyushu69/piyushu69/actions/workflows/portfolio.yml) · [AI study plan](https://github.com/piyushu69/piyushu69/blob/main/.github/projects.json)

I use Codex to help write, test and document these projects. My study forks keep their upstream attribution. The pull requests above show the changes I’ve proposed.

## Earlier work

[Angular blog](https://github.com/piyushu69/Lets-Blog) · [JavaScript issue board](https://github.com/piyushu69/Issue_Management_system) · [Java practice](https://github.com/piyushu69/LeetCode) · [Python lab](https://github.com/piyushu69/python-lab)
