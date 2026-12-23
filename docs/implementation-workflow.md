# Building the SystemCore drivetrain in eight milestones

Use this workflow in the robot implementation project after [setup](../README.md). M0–M7 organize software work. The spec’s “First milestone” describes the eventual physical demonstration. The [SystemCore specification](../2027-SystemCore-Foundation-v1.9.md) §7 defines commissioning stages A–F, including C2. **M7 prepares the software package. Student handoff needs separate TEST-04 evidence. Only the commissioning process can authorize robot motion.**

## How to work through a milestone

Start with the last accepted result. Choose one observable behavior and write down what should happen when it succeeds and when something goes wrong. Implement safety checks, tests, teaching comments and useful logs alongside the behavior. M4 and M5 finish coverage begun in M2.

Before closing each milestone, show the listed result, link the evidence and apply the [review checklist](review-checklist.md). Use [coding guidelines §6](coding-guidelines.md#6-require-independent-simplicity-and-readability-reviews) for reader tasks. Keep unfinished checks visible. Independent work can continue while a dependency is blocked.

Build the [robot documentation](coding-guidelines.md#8-leave-the-next-student-a-usable-project) alongside the code. Start the README and build help at M1. Diagram the working SIM path at M2. Add views, debugging entries and pit checks as M3–M5 introduce behavior. Label unfinished paths and unknown wiring.

## M0 — Understand the requirements and check compatibility

Start with the documents in `docs/biocore/` and the source commit in `docs/biocore/REVISION`. Read the specification and guidelines. Inspect existing software, equipment records and unresolved CFG-04 questions. Start a requirement map separating desktop tests from measurements that need a robot.

Before running a template, check the Gradle wrapper, installed Java compiler and runtime against the chosen release. Confirm a command-based project for Team 4564, including team preferences and the deploy target. A vendor example can use a different team number or omit the scheduler entirely. Exclude the pinned bundle from formatting and generation. Compare it with the source commit after project creation and after the build.

Use SYS-02 through SYS-05 to check official releases and run a small compatibility probe. Build, launch simulation, record and replay a log, inspect packaging and repeat the clean build offline. **Exit when** the team can reproduce the selected desktop stack, explain rejected combinations and identify exactly which target checks remain open. Record versions and results.

### If Gradle or Java fails before compilation

Run these checks from the **robot project**. Open `build.gradle` for the required Java version and `gradle/wrapper/gradle-wrapper.properties` for the distribution URL. The alpha 7 example uses JDK 25 and Gradle 9.4.1. Follow your selected template when its versions differ.

1. Run `java -version`, `javac -version` and `./gradlew --version` (Windows PowerShell uses `.\gradlew.bat --version`). A missing `javac` means the compiler is unavailable on your path. Select the full matching JDK from the WPILib installation or a trusted JDK distributor. Set `JAVA_HOME` to its root and put its `bin` first on PATH. Match the IDE's Gradle JVM. Reopen the terminal and verify both launcher and daemon versions.
2. If the wrapper cannot download Gradle, check the exact distribution URL and its redirects from the same network. A browser or curl can succeed while Java fails. On a network requiring a proxy, use the [Gradle proxy settings](https://docs.gradle.org/current/userguide/networking.html) in the **user's** Gradle home. Set both HTTP and HTTPS proxy hosts and ports as appropriate. Use the approved Java trust store for certificate errors. Never disable certificate checks or commit private network settings.
3. Retry the wrapper with a fresh writable Gradle home containing any required network settings. Check the distribution against the [published checksum](https://gradle.org/release-checksums/). Keep the project wrapper and pinned versions. Run `./gradlew clean build` and then `./gradlew --offline clean build` using the same warmed cache. Inspect test results. A successful wrapper launch proves only that Gradle starts.

If the next error names a plugin, a vendor library or a compiler task, record that specific dependency or task. Keep the first error and rerun log. If Spotless reports a P2 cache lock during parallel builds, let the first build finish and rerun sequentially. Never downgrade a project just to silence a toolchain error.

## M1 — Create the project and configuration

Use the UNREVIEWED defaults in SAFE-03 for desktop fixtures only. Test rejection of incomplete real profiles and missing CFG-12 stage files. With a working desktop stack, create or adapt the WPILib project. Identify where controller inputs enter, where Drive decides, and where the device adapter sends outputs. Sketch that path using actual class names. Keep real devices closed in simulation and replay.

Implement the DEV profile, validation, generated status report and packaging checks in CFG-01 through CFG-12. **Exit when** an incomplete DEV profile builds and reports missing fields safely, a mismatched package fails closed, and tests prove that zero, false and unknown remain distinct. Show that the packaged program starts from an empty working directory.

## M2 — Prove one desktop control path

Use M1’s project and a separate synthetic SIM fixture. Follow one forward stick request through the actual binding, default command, final safety check and fake device adapter. Use a scripted clock. Log the inputs, decision reason and dispatched request.

Run the [DRV-04 example](coding-guidelines.md#example-acceptance-sequence-for-systemcore-drv-04). Also interrupt the command under demand and show that holding forward cannot restart motion. Demonstrate the incomplete DEV case alongside the successful SIM case. **Exit when** repeatable tests show success, inhibition and recovery at the adapter and independent review clears the example for reuse.

## M3 — Complete drivetrain and driver controls

Extend the reviewed example to all four corners. Implement §4, including heading reference, speed selection, ramping, precision, directional pad and wheel lock. Connect the real adapter behind configuration and permission checks. Leave real motion inhibited without the required evidence.

**Exit when** automated checks demonstrate correct corner order, signs and units, field-relative commands at several headings, simultaneous inputs, combined translation and rotation limits, and ordinary stick release. Verify the ramp to zero drive with active azimuth hold. Verify D-pad ramp and immediate two-axis neutral on release. Separately test inhibition from nonzero demand. It bypasses the ramp and requests neutral on both drive and steering.

**Test beyond the fake adapter.** Use a desktop-only, complete in-memory test fixture shaped like DEV isolated from the real profile and SIM. Exercise the production request conversion and stop path using supported vendor simulation or a recorder at the final vendor call. Never package synthetic data or open real hardware. Check units, signs, control mode and device mapping where observable. Show a valid request reaches that boundary and inhibition replaces it with the reviewed SAFE-07 action. Returning early or sending Idle alone must fail. If the installed API cannot be exercised, mark that coverage blocked. Flag physical direction checks for commissioning.

## M4 — Complete safety, fault handling and power monitoring

Implement PWR-01 through PWR-03 and the DEV portions of PWR-04 and PWR-06. Compare healthy commands with independently expected values. Leave PWR-05 as design guidance until mechanisms exist. Use M3’s working requests to test §5 and CFG-12/13 under load in fake hardware. Inject stale data, a controller reset, missing permission, a failed write and brownout. Inject one failed neutral write. Verify attempts to neutralize all eight reachable motors continue despite the failure, OUTPUT_FAILED latches and old demand cannot return. Compare a lost power distribution reading with a critical drivetrain fault.

**Exit when** each software fault test shows the required response, driver message and recovery, including interruption and failed recovery attempts. Document the independent stop mechanism and C2 measurement plan. A scheduler test cannot establish what the motors do when Java freezes.

## M5 — Complete simulation, logging, replay and diagnostics

Run the integrated controls and faults against the §6 simulation. Compare estimated motion with independent simulated motion. Save an AdvantageKit log from the first disabled drive evaluation through driving, interruption and recovery. Replay it without live controls or device writes.

**Exit when** the replay matches TEST-01, a missing cycle is detected, the driver can identify a failed corner from the displayed reason, and desktop tests cover unavailable logging and disconnected viewers. Link the log, comparison and telemetry guide. Separate desktop timing results from target measurements.

## M6 — Check integration and specification coverage

Start from a clean checkout of the integrated revision. Run the build and test procedure in coding guidelines §7. Complete stage A and the desktop portions of TEST-01 and TEST-03. Track floor stopping distance and installed Driver Station edge verification as physical checks. Keep affected speed increases blocked until verified. Check DOC-01 coverage, render all eight views, verify links and compare guides with actual messages and tests. Prepare hidden desktop cases for M7. Check the report for skipped cases and exercise the packaged application.

**Exit when** every applicable requirement through M6 has a linked implementation and passing desktop evidence or a clearly identified physical procedure for a hardware-only check. Resolve unexplained failures, coverage gaps and conflicts before claiming stage A. Record the highest supported commissioning stage separately.

## M7 — Prepare students and the commissioning team

Give a fresh reader the M6 revision and robot project instructions. Check the walkthrough, troubleshooting, log retrieval and rollback instructions against that revision. Run the integrated handoff review including the blind cases and offline pit check in coding guidelines §8. Use a reader who has not seen the answers. After corrections, repeat affected M6 checks and review the revised package. Record actual student results for TEST-04 separately.

**Software package ready** requires M0–M6 acceptance, passing guide exercises and independent confirmation that the exact build, open measurements, stop procedures and next permitted checks are discoverable. List physical checks separately. Record **student handoff pending** until a student traces one movement and diagnoses a missing corner from driver messages and a log (TEST-04). Only then mark the student handoff accepted. An agent review cannot supply this evidence. Use CFG-07 to distinguish disabled discovery, powered checkout and integrated motion.

## When work cannot proceed as planned

- **Partial project.** Map existing work to these milestones. Reproduce the evidence and resume at the first gap. Preserve verified work.
- **Blocked stack.** Identify the failing probe and dependency. Continue independent requirements, configuration and test design. If profile data changes before the generator is ready, keep the interim missing-field list current and mark CFG-06 pending. Replace that list with the generated report in M1. Leave dependent builds unverified.
- **Missing hardware.** Keep unknown values unset. Record the next measurement and revisit it when equipment or evidence changes. Continue desktop work without repeating answered questions.
- **Reviewer unavailable.** Mark the milestone **REVIEW PENDING**. Continue unrelated work and defer copying an unreviewed pattern.
- **Failing test.** Save the failing sequence, fix the cause and rerun the case and affected regressions. Keep both results.
- **Spec amendment.** Record conflicts in `DEVIATIONS.md`. Keep affected motion inhibited. On adoption, update the document bundle and revision together, identify changed requirements and reopen dependent tests, reviews and permissions.

## Leave a record for the next person

For each milestone use ACCEPTED only after its exit criteria and required reviews pass. Otherwise report the open checks and highest consecutive accepted milestone. A demo, a plan or a successful build alone is incomplete. Update the records in coding guidelines §8 with each change. In the milestone report, link requirement IDs to changed files, commands, expected and observed results, review findings and evidence for that revision. Separate software tests, simulation, replay and physical results. Mark unperformed checks **NOT VERIFIED** with the reason, next action and responsible person or team. State what can proceed safely today.
