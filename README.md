[![Piyush Upadhyay · Software engineer · Explore my interactive portfolio](https://raw.githubusercontent.com/piyushu69/piyushu69/main/portfolio.png)](https://piyushu69.github.io/)

[**Interactive portfolio ↗**](https://piyushu69.github.io/) &nbsp; · &nbsp; [Open-source work](#open-source) &nbsp; · &nbsp; [Projects](#projects-you-can-run-locally) &nbsp; · &nbsp; [![Daily portfolio checks](https://github.com/piyushu69/piyushu69/actions/workflows/portfolio.yml/badge.svg)](https://github.com/piyushu69/piyushu69/actions/workflows/portfolio.yml)

I’m **Piyush Upadhyay**, a software engineer working on Python backends and AI applications. I like starting with a failure I can reproduce, then writing a test that would catch it next time.

[Replay 32 competing approvals](https://piyushu69.github.io/#work), adjust a search model’s cutoff, or inspect the two mistakes my Iris classifier made. The [site source](https://github.com/piyushu69/piyushu69.github.io) includes the recorded data and a custom 3D canvas renderer.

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

## Background

I studied computer science and engineering at GLA University. My earlier work includes Java and Android development at Spark Foundation and web development as a software engineering trainee at Nirvana Solutions.

**Practice archive** · [24 Java solutions](https://github.com/piyushu69/LeetCode) · [Python exercises](https://github.com/piyushu69/python-lab) · [Web development practicals](https://github.com/piyushu69/Fullstack_assignment12)

## Earlier web projects

[Angular blog](https://github.com/piyushu69/Lets-Blog) · [JavaScript issue board](https://github.com/piyushu69/Issue_Management_system) · [Résumé layout](https://github.com/piyushu69/Resume-Builder)
