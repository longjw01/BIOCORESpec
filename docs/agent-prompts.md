# Tasks for a coding agent

Follow [setup](../README.md#start-on-windows-with-vs-code) in a separate robot workspace. Copy **one** block. The primary task is 1. Use 3 only for a short demonstration. Each task assumes pinned documents under `docs/biocore/`. The [workflow](implementation-workflow.md) defines M0–M7 and the [checklist](review-checklist.md) defines independent acceptance.

## 1. Build one delivery

```text
Work in the robot project. Read docs/biocore/REVISION, the bundled README,
the entire selected robot specification, coding guidelines, implementation
workflow and review checklist. Verify the source and inspect the workspace.
Preserve existing work. Verify the generated robot root and starter build before M0.
Check the selected Commands v2 layout against SW-02 before scaling.
Include the SW-03 scheduling test at M3. Apply NEXT-02 when adding mechanisms.
Use SYS-01 and SYS-05. Do not create a nested project.

Read the student drive overview. Keep SAFE-03 defaults desktop-only.
Keep Full locked. Investigate independent stop feasibility at M0.
Build SIM-01 at M2. Add the SIM-03 view and checks through the selected
milestone. Reserve SIM-02 physics and the 3D comparison for M5.
Run the README first drive, scripted tests and complexity review before scaling. Mark unobserved
GUI results pending.

Default to Foundation through M4. Only target Practice through M7
when explicitly requested. Follow the delivery plan and stop at its exit. Build a
requirements map for the selected delivery first. Foundation needs no hardware answers. For Practice use CFG-04 and CFG-05.
Read supplied Tuner X constants as data and the worksheet in the robot
project. Compare with docs/biocore/docs/measurement-guide.md. Show the
mapping and ask only for missing or conflicting values needed now.
Never run generated code, infer calibration or grant motion. Persist partial answers. Unknowns stay unknown. Continue
independent desktop work without waiting for hardware or routine approvals.

Use plain Java, teach unfamiliar ideas in comments and keep one owner per
decision. Test real bindings through final dispatch with fake devices.
Arrange separate independent reviewers at the required checkpoints.
Fix confirmed problems, rerun tests and have corrections rechecked before
reusing the design. If review is unavailable, record REVIEW PENDING,
hold dependent acceptance and continue unrelated work.

Build only the guides and tests due at this delivery under §8.
Prove production conversion and stop behavior beyond fake IO.
For Practice replay drive decisions separately from scheduler tests
and run the M7 blind and offline checks. Separate actual student proof.
Report revision, changes, commands,
test counts, reviews, unresolved IDs, next actions and physical holds.
Never invent a measurement or approval, deploy or operate hardware.
```

## 2. Continue implementation

```text
Read docs/biocore/ and its REVISION. Resume the requested or last recorded delivery.
Default to Foundation when unspecified. Stop at its exit. Check actual code, tests and evidence against the last handoff.
Preserve working code and unrelated edits. Reopen invalidated checks.
Check the SIM-03 view through the current milestone.
Check SW-02 organization and SW-03 ownership at the applicable milestones.
Check DOC-01 guides and TEST-04 evidence for the current milestone.
Finish missing work, run independent reviews and rechecks, and report
changes, evidence, remaining gaps and physical holds. Desktop only.
```

## 3. First desktop demonstration

```text
Read docs/biocore/ and its REVISION. Complete M0–M2 only on desktop.
Verify the project root and starter build. Add the SIM-01 interactive
forward and reverse exercise with the actual gate, keyboard and controller
support. Build only the M2 row of SIM-03. The example shows later features.
Document launch and controls. Run the README first drive or mark interactive verification pending if unavailable.
Show incomplete DEV blocking motion. Use synthetic inputs through the
real bindings to demonstrate successful SIM drive, interruption, held
stick rejection and recovery. Show adapter outputs and logged reasons.
Diagram the SIM path and document its troubleshooting steps only.
Compare actual packages with SW-02. Obtain M1 architecture review before scaling. Run the M2 complexity and
reader exercise, fix and recheck. Report tests,
gaps and next milestones. Do not claim stage A or full completion.
```

## 4. Apply a specification change

```text
Compare the current docs/biocore/ revision with the supplied new approved
bundle. Verify both bundles against their source commits. If either is missing
or unverified, hold migration and report what is needed. Compare docs
even if the spec version is unchanged. Map changed,
removed and new IDs to code, tests, docs and affected approvals. Preserve
unrelated behavior and evidence. Apply approved changes on desktop,
replace the tracked bundle and pin together, verify links and contents,
update affected robot diagrams and guides, run regressions and
independent rechecks.
Report conflicts, invalidated checks and remaining hardware work.
```

## 5. Adversarial review

```text
Read docs/biocore/ and audit the implementation independently using its
review checklist. Verify DOC-01 and TEST-04 at their milestones.
Finish applicable blind exercises before inspecting source. Challenge
SW-02 navigation and SW-03 ownership at their milestones. For extensions,
check NEXT-02 including early completion and independent operation.
Read-only desktop review. Try to make an always-neutral
drive, stale demand or incorrect configuration pass the tests. Trace a
valid command to dispatch. Report findings with severity, IDs,
reproduction and evidence. List missing coverage separately.
```

## 6. Simplify an implementation

```text
Using docs/biocore/, trace one operator action and its failure path.
Find repeated decisions, forwarding layers and hidden state. Compare a
simpler option with the current behavior. Preserve device boundaries,
independent protection and timing. Propose changes first. Only if edits
are authorized, characterize behavior, simplify, retest and get an
independent recheck. Include affected diagrams and guides in the review.
Report evidence and unresolved risks. Desktop only.
```

## 7. Review student readability

```text
Use the reader exercise in docs/biocore/docs/coding-guidelines.md.
For M7, run §8 blind cases and offline pit check before inspecting code.
Report missing fixtures or exposed answers as pending.
Independently predict, diagnose and change a simulated example in a
disposable copy. Record the first wrong turn and any hints. Identify
misleading comments and propose specific replacements. Report the
reader type. Leave the project unchanged. No hardware.
```

## 8. Prepare for commissioning

```text
Read docs/biocore/. Compare the profile, validator messages, stack and
evidence with CFG-07, CFG-12 and section 7. List missing items by stage,
responsible discipline, action and required proof. Separate desktop,
discovery, secured testing and floor holds. Check PIT_GUIDE.md against
stop procedures and flag missing guide evidence. Prepare a checklist only.
Do not approve motion, deploy, connect to devices or cause motion.
```

## 9. Diagnose a robot problem

```text
Read docs/biocore/ and the supplied symptom and logs. Match build,
profile and run first. Follow PIT_GUIDE.md and DEBUGGING.md, flagging
missing or misleading steps. Trace inputs, owner, gate, dispatch and measured
response. Separate observed facts from hypotheses. Reproduce on desktop
if possible. Report the smallest discriminating test, likely causes,
evidence gaps and proposed regression. No edits or hardware actions.
```

## 10. Adapt for competition

```text
Read docs/biocore/ including NEXT-01 and NEXT-02. Review current season
rules and stack compatibility. Reuse verified source and tests. Only when
hardware is known, start COMP with blank installation fields and no
approvals (CFG-01). Until then limit work to planning and isolated SIM.
Preserve DEV. Use Competition preparation with all eight views and six
blind cases. Apply the workflow and independent reviews for COMP on
desktop. Recheck the robot diagrams and both guides against COMP.
List rule conflicts, new measurements, repeated tests and
physical sign-offs needed. Keep Full locked. Do not add unapproved
features, approve motion, deploy or operate hardware.
```
