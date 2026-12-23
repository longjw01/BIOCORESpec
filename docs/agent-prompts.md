# Tasks for a coding agent

Follow [setup](../README.md#start-in-five-minutes) in a separate robot workspace. Copy **one** block. The primary task is 1. Use 3 only for a short demonstration. Each task assumes pinned documents under `docs/biocore/`. The [workflow](implementation-workflow.md) defines M0–M7 and the [checklist](review-checklist.md) defines independent acceptance.

## 1. Build the complete robot software

```text
Work in the robot project. Read docs/biocore/REVISION, the bundled README,
the entire selected robot specification, coding guidelines, implementation
workflow and review checklist. Verify the source and inspect the workspace.
Preserve existing work. In an empty project start with SYS-01 and SYS-05.

Read the student drive overview. Keep SAFE-03 defaults desktop-only.
Keep Full locked. Replay drive decisions under OBS-07 and test real
scheduling separately.

Implement the complete DEV drivetrain software through M0–M7. Build a
requirements map first. Start CFG-04 with only the unresolved questions
that matter now. Persist partial answers. Unknowns stay unknown. Continue
independent desktop work without waiting for hardware or routine approvals.

Use plain Java, teach unfamiliar ideas in comments and keep one owner per
decision. Test real bindings through final dispatch with fake devices.
Arrange separate independent reviewers at the required checkpoints.
Fix confirmed problems, rerun tests and have corrections rechecked before
reusing the design. If review is unavailable, record REVIEW PENDING,
hold dependent acceptance and continue unrelated work.

Build the robot README, Mermaid views, DEBUGGING.md and PIT_GUIDE.md
with each feature under coding guidelines §8. Verify DOC-01 at M6 and
run blind desktop and offline guide checks at M7. Separate student proof.
Prove production request conversion and stop behavior beyond fake IO.
The first demo is only a checkpoint. Finish every achievable milestone,
including real IO implementation where supported, simulation, replay,
logging, student instructions and commissioning preparation. Audit each
requirement against actual evidence. Report revision, changes, commands,
test counts, reviews, unresolved IDs, next actions and physical holds.
Never invent a measurement or approval, deploy or operate hardware.
```

## 2. Continue implementation

```text
Read docs/biocore/ and its REVISION. Resume the complete workflow through
M7. Check actual code, tests and evidence against the last handoff.
Preserve working code and unrelated edits. Reopen invalidated checks.
Check DOC-01 guides and TEST-04 evidence for the current milestone.
Finish missing work, run independent reviews and rechecks, and report
changes, evidence, remaining gaps and physical holds. Desktop only.
```

## 3. First desktop demonstration

```text
Read docs/biocore/ and its REVISION. Complete M0–M2 only on desktop.
Show incomplete DEV blocking motion. Use synthetic inputs through the
real bindings to demonstrate successful SIM drive, interruption, held
stick rejection and recovery. Show adapter outputs and logged reasons.
Diagram the SIM path and document its troubleshooting steps only.
Obtain M1 architecture review before scaling. Run the M2 independent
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
Keep blind exercises separate from source inspection.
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
Read docs/biocore/. Compare the profile, status report, stack and
evidence with CFG-07, CFG-12 and section 7. List missing items by stage,
responsible discipline, action and required proof. Separate desktop,
discovery, secured testing and floor holds. Check PIT_GUIDE.md against
stop procedures and flag missing guide evidence. Prepare a checklist only.
Do not issue permits, deploy, connect to devices or cause motion.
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
Preserve DEV. Apply the workflow and independent reviews for COMP on
desktop. Recheck the robot diagrams and both guides against COMP.
List rule conflicts, new measurements, repeated tests and
physical sign-offs needed. Keep Full locked. Do not add unapproved
features, issue permits, deploy or operate hardware.
```
