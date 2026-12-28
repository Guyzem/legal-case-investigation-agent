# How we work on this project

## Before every change
1. Read `SPEC.md` and the relevant design documents.
2. Confirm that the request fits the documented scope. If it conflicts with the SPEC, stop and explain the conflict.
3. Write a short plan (3–5 steps) and wait for approval before making changes.
4. Create or use a dedicated Git branch. Do not work directly on `main`.

## While making a change
5. Make only the changes in the approved plan. Do not silently add features or rewrite unrelated documents.
6. For documentation changes, check that claims are supported by project evidence and clearly label items as planned, configured, executed, or independently verified.
7. Never add real client documents, personal data, API keys, passwords, or other secrets to the repository.

## Before finishing
8. Run the relevant checks. For documentation-only changes, check links, consistency, terminology, and whether claims match the source files. For code changes, run the automated tests and add a test for the new behavior.
9. Update documentation and record any tests that were not run.
10. Commit one coherent request at a time, with a message explaining what changed and why.
11. Open a Pull Request for review. Do not merge to `main` without explicit approval.

## Bugs or issues outside the request
Open a GitHub Issue with reproduction steps and expected/actual behavior. Do not fix unrelated problems silently.

## Evidence rule
A successful response in chat is not proof that the system works. Report the actual command output, test result, or platform evidence. If a check was not performed, say so.
