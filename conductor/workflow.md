# Project Workflow

## Guiding Principles

1. The Plan is the Source of Truth: All work must be tracked in `plan.md`
2. The Tech Stack is Deliberate: Changes to the tech stack must be documented in `tech-stack.md` *before* implementation
3. Test-Driven Development: Write unit tests before implementing functionality
4. High Code Coverage: Aim for >80% code coverage for all modules
5. User Experience First: Every decision should prioritize user experience
6. Non-Interactive & CI-Aware: Prefer non-interactive commands. Use `CI=true` for watch-mode tools.

## Task Workflow

### Standard Task Workflow (Implementation Only)

1. Select Task: Choose the next available task from `plan.md`.
2. Mark In Progress: Edit `plan.md` and change the task from `[ ]` to `[~]`.
3. Write Failing Tests (Red Phase): Create tests and confirm failure.
4. Implement to Pass Tests (Green Phase): Write minimum code to pass tests.
5. Refactor (Optional): Improve code quality while maintaining passing tests.
6. Verify Coverage: Ensure new code meets the >80% target.
7. Document Deviations: Update `tech-stack.md` if the design changes.
8. Update Plan: Mark the task as `[x]` in `plan.md`. **Do not commit at this stage.**

---

### Phase Completion Verification and Checkpointing Protocol

**Trigger**: This protocol is executed immediately after the final task of a Phase in `plan.md` is marked `[x]`.

1. Announce Protocol Start: Inform the user that the phase implementation is complete.
2. Ensure Test Coverage:
   - Run `git diff --name-only <previous_checkpoint_sha> HEAD` (or from first commit) to identify changed files.
   - Verify all new code files have corresponding tests.
3. Execute Automated Tests: Announce and run the test suite (e.g., `just test`).
4. Manual Verification: Propose and execute a step-by-step manual verification plan for the user.
5. Await User Feedback: PAUSE for explicit user confirmation.
6. **Consolidated Phase Commit**:
   - Stage all changes (both implementation code and the updated `plan.md`).
   - Perform a single commit for the entire phase: `feat(scope): Complete Phase X - <Phase Name>`.
7. **Attach Auditable Git Notes**:
   - Step 7.1: Draft a summary of all tasks completed in this phase, including verification results.
   - Step 7.2: Use `git notes add -m "<summary>" <commit_hash>` to attach the report to the phase commit.
8. Record Phase Checkpoint:
   - Update the phase heading in `plan.md` with the new commit SHA: `## Phase X: Name [checkpoint: <sha>]`.
   - **Perform a final amend or small commit** to seal the `plan.md` with the SHA if necessary, though ideally, the SHA is recorded in the following phase's context.
9. Announce Completion: Confirm the phase is finalized and the git note is attached.

## Quality Gates

Before marking a Phase complete, verify:
- [ ] All tests pass and coverage >60%
- [ ] Documentation (docstrings, etc.) is updated
- [ ] No linting or static analysis errors
- [ ] Implementation aligns with `tech-stack.md`

## Commit Guidelines

### Message Format

Commit messages should be:
```
<type>(<scope>): <description>
```
Available types:
- chore: common tasks that did note change source and test files
- project: project related tasks
- fix: A bug fix
- refactor: refactor code without change behaviour
- docs: update documents
- test: add testings
*Note: Since commits now happen per-phase, the description should reflect the phase's achievement.*

## Definition of Done

A Phase is complete when:
1. All tasks within the phase are implemented and tested.
2. A single consolidated commit exists for the phase.
3. Git notes are attached with the verification summary.
4. `plan.md` reflects the `[x]` status and checkpoint SHA.
