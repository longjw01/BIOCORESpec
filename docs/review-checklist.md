# Independent review checklist

Use this procedure to decide whether a software milestone is ready. Keep the review record in the pull request or test report. **Software acceptance never authorizes motion.** The [SystemCore specification](../2027-SystemCore-Foundation-v2.2.md) governs commissioning and motion limits.

## When to review

| Required milestone | Reviewer’s main question |
|---|---|
| First working desktop example, before repeating the design | Can I trace success, rejection and recovery without guessing which method decides? |
| New subsystem or control pattern, major change to ownership, safety or recovery | Who can request action, who can stop it and how does the driver learn why? |
| Integrated handoff before powered checkout or competition reuse | Do interruption, recovery and fault isolation still work across subsystems? |

One review can cover overlapping milestones. Choose a student, mentor or separate coding agent who did **neither the design nor the implementation** of the change. If none is available, record **REVIEW PENDING**. Continue independent work and hold the affected milestone.

At M0 check requirements and tool evidence. At M1 obtain an independent architecture review before scaling the design. At M2 reproduce the [first drive](../README.md#first-successful-drive), check disable and held-input recovery, then perform the first full reader exercise and independent [complexity review](coding-guidelines.md#complexity-review). During M3–M5 combine overlapping reviews of new behavior. At M6 independently audit every requirement. At M7 check the integrated handoff. Pending review blocks acceptance and copying the affected pattern. The author can still prepare independent work.

## Run the review

```mermaid
flowchart LR
    A[Independent review] --> B{All required checks pass?}
    B -->|No| C[Fix or gather evidence]
    C --> D[Rerun affected tests]
    D --> A
    B -->|Yes| E[Record software acceptance]
```

- [ ] **Author** identifies the revision, milestone, changed behavior, requirement IDs and test commands. Save the walkthrough until after the reader’s first attempt.
- [ ] At M7 run the blind cases and offline pit check first, before sharing source, tests or a walkthrough. If a reviewer already knows the answers, use a fresh independent reader.
- [ ] **Reviewer** follows the [reader exercise in §6](coding-guidelines.md#reader-exercise) at the scope specified there. Record the first wrong turn, predictions and any hints before discussing fixes.
- [ ] Trace a valid request and a blocked one from the binding through the final safety decision to the fake device. From M3 also check production conversion and neutral dispatch beyond that fake. Compare actual output, driver reason and recovery with the requirement. Try interrupting the command while demand is active.
- [ ] Find repeated decisions, unnecessary forwarding and misleading comments. Ask what failure each added layer prevents. Check the explanation of units, timing and physical effects against the code.
- [ ] Inspect the [test evidence in §7](coding-guidelines.md#7-test-behavior-and-leave-useful-evidence). Confirm the relevant tests ran on this revision. Identify skipped, cached and failed checks. Keep the first failure and the rerun.

For each review apply the relevant checks below. At the integrated audit cover all of them. For an early design or documentation review, walk the proposed procedure, record what cannot yet be executed and defer device checks to their proper milestone.

| Challenge | Evidence to seek |
|---|---|
| Compliance and functionality | Trace each applicable ID to code and evidence. Would an always-neutral robot pass? Check positive output and recovery. |
| Setup | Start with blank DEV. Check Foundation asks no hardware questions. Compare manual and imported values, valid zeros, missing offsets, a conflicting corner and a wrong target. Reject any import that raises limits. |
| Scope and commissioning | Check the selected delivery exit, SYS-05 stall evidence, CFG-12 label versus controls change, timing margins and driver feedback or named hardware holds. |
| 2D Drive view (M2–M5) | Walk the applicable [SIM-03 rows](../2027-SystemCore-Foundation-v2.2.md#the-2d-drive-view). Try a veto while moving and a wheel still turning toward its target. Would drawing the request as feedback pass? From M3 onward compare identical scripted inputs with rendering off. Record live checks separately. |
| Interactive simulation (M5) | Follow the [3D exercise](../README.md#drive-in-3d-at-m5) from a fresh viewer. Verify the ghost comes from independent motion by checking the SIM-02 radius error. Distinguish live results, log playback and OBS-07 decision replay. |
| Driving and replay | Test every D-pad exit and ordinary stick release. Check SAFE-03 boundaries and reject stale approvals. Compare drive decisions under OBS-07 and separately test the actual scheduler under TEST-01. |
| FRC engineering and safety | Verify scheduler ordering, vendor compatibility, device ownership and limits. Distinguish sag, limiting and a real trip. Look for double-counted loads and unnecessary performance caps. Challenge stale demand, retained writes, missing configuration and loss of feedback. |
| Robot documentation (M6, DOC-01) | From the robot README, find the guides and records due for the delivery. Render the applicable [views](coding-guidelines.md#show-how-the-robot-works). Compare arrows, source links, log keys, healthy behavior and recovery steps with the tested revision. |
| Handoff (M7, TEST-04) | Before showing the reader any answers, run the [blind cases and offline pit check](coding-guidelines.md#test-the-guides-on-desktop). Require two unaided passes for Practice or six for Competition preparation and a safe offline stop decision from the one or two printed pages. Record failures and fresh retests. Track the actual student exercise separately. |
| Simplicity, readers and comments | Remove a proposed layer mentally. What breaks? Compare explanations with actual timing and physical effects. Distinguish agent feedback from student evidence. |
| Test quality | Verify the production path, time boundaries, adverse sequences and observed results. Check that the test can detect the defect. |
| Maintenance and documentation | Locate a calibration, identify invalidated checks and restore a matching build using only the instructions. |

### Challenge ownership and concurrency

Run these checks after any applicable blind exercises. Record expected and observed owners, requests and outputs against the reviewed revision.

- **M1–M2, SW-02.** Compare actual packages with the [team conventions](coding-guidelines.md#organize-a-command-based-project). At M2 ask the reader to find the default command, its binding, limit and output owner. Where would an independent elevator action go? Record wrong turns. Check for misleading starter code or pure forwarding.
- **M3, SW-03.** Inspect the [scheduler exercise](implementation-workflow.md#m3--complete-drivetrain-and-driver-controls). Would an always-neutral Drive pass? Would a second command that never actually starts pass? Check fresh motion before, during independent work and after recovery from interruption.
- **When a mechanism is added, NEXT-02.** Compare intended and actual ownership across the entire composition. Try an early finish while another child continues, a blocked action outside the sequence and each documented dependency failure. Verify the specified stop or hold, permitted overlap, recovery and isolation. Require the NEXT-02 interaction cases, PWR-04/05/06 evidence and TEST-04 checks for the extension.

## Resolve findings and decide

Give each finding an ID, severity, affected requirement or document, reproducible evidence, failure scenario, proposed fix, verification method and status. Combine duplicates. Check claims against authoritative sources before editing.

| Severity | Action |
|---|---|
| Critical | Unsafe behavior or fundamental failure. Stop affected progression immediately. |
| High | Wrong behavior, omitted requirement or serious architecture issue. Fix before acceptance. |
| Medium | Meaningful clarity, maintenance or coverage issue. Fix or document a specific rationale and residual risk accepted by the independent reviewer. |
| Low | Minor issue. Fix when beneficial. |
| Suggestion | Optional preference. Compare the cost before adopting. |

After three rounds without convergence, investigate the underlying design or conflicting requirements. Ask for a team decision if needed. Never waive a blocker because a round limit was reached. Avoid reopening resolved findings without new evidence.


**Block acceptance** for incorrect behavior, missing required evidence, a safety decision the reader cannot trace, duplicate rules that can disagree, contradictory comments or misleading code that causes a wrong prediction. Record the location, expected and observed result, consequence and a way to reproduce it. Keep equivalent style choices as suggestions.

The author fixes the cause and reruns affected tests. An independent reviewer repeats the affected tasks with the same starting information, checks the fix and looks for regressions. Use a fresh reader if coaching revealed the answer. Repeat until all blockers are closed and required checks pass on the final revision.

Mark **ACCEPTED** only for the reviewed scope. Mark unresolved blockers **CHANGES REQUIRED** and outstanding independent checks **REVIEW PENDING**. Record unperformed checks as **NOT VERIFIED** with a reason. Without a student, software review can proceed while student comprehension remains **NOT VERIFIED**. SystemCore TEST-04 still requires a student for handoff.

## Copy into the review record

| Field | Entry |
|---|---|
| Milestone, requirements, revision and date | |
| Independent reviewer, role and task | |
| Prediction, first confusion, hints and actual outcome | |
| Test commands and evidence by unit, integration, simulation, replay and hardware | |
| Findings, fixes, revised commit and independent recheck | |
| Student evidence or NOT VERIFIED | |
| Decision, remaining checks and responsible person | |
