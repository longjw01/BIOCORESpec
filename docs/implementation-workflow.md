# Building the SystemCore drivetrain in eight milestones

Use this workflow in the robot implementation project after [setup](../README.md). M0–M7 organize software work. The spec’s “First milestone” describes the eventual physical demonstration. The [SystemCore specification](../2027-SystemCore-Foundation-v2.2.md) §7 defines commissioning stages A–F, including C2. **M7 prepares the software package. Student handoff needs separate TEST-04 evidence. Only the commissioning process can authorize robot motion.**

## Choose a delivery

Choose one goal and stop at its exit. Default to **Foundation**. M numbers track software work. Letters A–F in the spec track commissioning. No software delivery grants hardware authority.

| Goal | Work and exit |
|---|---|
| Foundation | M0–M4. Demonstrate four-module SIM drive with synthetic feedback, production conversion and stop tests, safety, power and a retrievable input-to-output log. Pass the Foundation documentation checks. Report unresolved target evidence. Desktop only. |
| Practice | Finish gaps through M7. Complete drive replay, diagnostics and stage A. Pass Practice guide checks before powered checkout. Track B–F separately with the team. Only call the chassis proven after F and student sign-off. |
| Competition preparation | Reuse the reviewed Practice work. Apply NEXT-01 and NEXT-02 to approved scope, complete all guide checks, extend replay and regression coverage to shipped features and repeat affected reviews. Keep COMP approvals separate. No speculative mechanisms. |

Use [guidelines §8](coding-guidelines.md#8-leave-the-next-student-a-usable-project) for the exact documentation due. Mark later work deferred to its named delivery. Never defer a safety prerequisite for the activity being attempted.

## How to work through a milestone

Start with the last accepted result. Choose one observable behavior and write down what should happen when it succeeds and when something goes wrong. Implement safety checks, tests, teaching comments and useful logs alongside the behavior. M4 and M5 finish coverage begun in M2.

Before closing each milestone, show the listed result, link the evidence and apply the [review checklist](review-checklist.md). Use [coding guidelines §6](coding-guidelines.md#6-require-independent-simplicity-and-readability-reviews) for reader tasks. Keep unfinished checks visible. Independent work can continue while a dependency is blocked.

Build the [robot documentation](coding-guidelines.md#8-leave-the-next-student-a-usable-project) alongside the code. Start the README and build help at M1. Diagram the working SIM path at M2. Add views, debugging entries and pit checks as M3–M5 introduce behavior. Label unfinished paths and unknown wiring.

## M0 — Understand the requirements and check compatibility

Identify the selected Commands v2 template and the existing package layout. Start with the documents in `docs/biocore/` and the source commit in `docs/biocore/REVISION`. Read the specification and guidelines. Inspect existing software, equipment records and available CFG-04 inputs. Foundation runs with no physical answers. For hardware, use the [worksheet](drive-worksheet.md) and [guide](measurement-guide.md). Start a requirement map separating desktop tests from measurements that need a robot.

Open the [already built project](../README.md#check-the-project). Use the new project for the probe or an isolated copy if it contains working code. Verify the wrapper, JDK, team 4564, SystemCore target and the [selected stack](../README.md#what-to-install). Check that Commands v2 is present and its scheduler runs exactly once per cycle. Keep the bundled design outside formatting and generation. Compare it to its source commit after building.

**Migrating an older project?** Work in a separate branch or copy. Compare the build, wrapper and project settings with a fresh Beta 1 Commands v2 project. Replace old manifests and processor entries together. Preserve the team, profiles and code. Check these changes before rerunning M0.

- Match the Pigeon model to the Phoenix drivetrain’s fourth type parameter, device factory, Pigeon arrangement and ID. Select the network explicitly under CAN-01. A simulated Pigeon 2 does not identify the installed gyro.
- Use WPILib’s `SystemcoreSim` for simulated supply voltage and `RobotController.getBatteryVoltage()` for battery readings. Check the [AdvantageKit migration guide](https://github.com/Mechanical-Advantage/AdvantageKit/blob/v27.0.0-beta-1/docs/docs/whats-new/migration-guide.md). Convert `Logger.getTimestampNanos()` to the expected units and explicitly enable power distribution logging if using AdvantageKit’s PDH logger. Verify a known time interval and the selected PDH in the log.

**Finish the vendor setup.** Confirm one Phoenix manifest and one AdvantageKit manifest under `vendordeps`. Follow the selected release's [AdvantageKit instructions](https://github.com/wpilibsuite/SystemcoreTesting/blob/main/AdvantageKit.md). Use the matching SkeletonTemplate ZIP as a reference for the annotation processor, logger setup and SIM versus replay launch settings. Preserve the command template, team and target. The sample uses team 6328 and disables the simulator GUI by default. Never overwrite the project with the sample.

For the Beta 1 Groovy build, if the processor is absent, add this inside the existing `dependencies` block once. Retain the WPILib processor. Adjust the path if the installed manifest name differs.

```groovy
def akitJson = new groovy.json.JsonSlurper().parse(file("vendordeps/AdvantageKit.json"))
annotationProcessor "org.littletonrobotics.akit:akit-processor:$akitJson.version"
```

Keep one `LoggedRobot` lifecycle with the real command scheduler. Verify generated inputs compile. Use the VS Code simulation extension selector to enable **Sim GUI** for interactive driving and disable all HAL simulation extensions during replay. Confirm the project actually starts. `simulateExternalJava` prepares launch settings and exits. A successful Gradle task alone cannot demonstrate an interactive session.

Record SAFE-05 feasibility under SYS-05 before choosing the production path. Identify unresolved expiration and restart behavior as a hardware hold. Use SYS-02 through SYS-05 to check official releases and run a small compatibility probe. Build, launch simulation, record and replay a log, open it in AdvantageScope (default Beta 1 format `.wpilogxz`), inspect packaging and repeat the clean build offline. **Exit when** the team can reproduce the selected desktop stack, explain rejected combinations and identify exactly which target checks remain open. Record versions and results.

### If Gradle or Java fails before compilation

Run these checks from the **robot project**. Open `build.gradle` for the required Java version and `gradle/wrapper/gradle-wrapper.properties` for the distribution URL. Compare with the [desktop baseline](../README.md#what-to-install) or the existing project’s verified pins.

1. In the VS Code PowerShell terminal, run `java -version`, `javac -version` and `.\gradlew.bat --version` from the robot project root. A missing `javac` means the compiler is unavailable on your path. Select the full matching JDK from the WPILib installation or a trusted JDK distributor. Set `JAVA_HOME` to its root and put its `bin` first on PATH. Match the IDE's Gradle JVM. Reopen the terminal and verify both launcher and daemon versions.
2. If the wrapper cannot download Gradle, check the exact distribution URL and its redirects from the same network. A browser or curl can succeed while Java fails. On a network requiring a proxy, use the [Gradle proxy settings](https://docs.gradle.org/current/userguide/networking.html) in the **user's** Gradle home. Set both HTTP and HTTPS proxy hosts and ports as appropriate. Use the approved Java trust store for certificate errors. Never disable certificate checks or commit private network settings.
3. Retry the wrapper with a fresh writable Gradle home containing any required network settings. Check the distribution against the [published checksum](https://gradle.org/release-checksums/). Keep the project wrapper and pinned versions. Run `.\gradlew.bat clean build` and then `.\gradlew.bat --offline clean build` using the same warmed cache. Inspect test results. A successful wrapper launch proves only that Gradle starts.

If the next error names a plugin, a vendor library or a compiler task, record that specific dependency or task. Keep the first error and rerun log. If Spotless reports a P2 cache lock during parallel builds, let the first build finish and rerun sequentially. Never downgrade a project just to silence a toolchain error.

## M1 — Create the project and configuration

**SW-02 architecture review.** Compare the actual Java packages with the [team conventions](coding-guidelines.md#organize-a-command-based-project). Show the first subsystem and IO boundary, the intended default command and its binding location. Check for unused template examples and explain deviations. Record the independent decision before accepting M1 or repeating this design.

Use the UNREVIEWED defaults in SAFE-03 for desktop fixtures only. Test rejection of incomplete real profiles and missing CFG-12 motion limits. With a working desktop stack, create or adapt the WPILib project. Identify where controller inputs enter, where Drive decides, and where the device adapter sends outputs. Sketch that path using actual class names. Keep real devices closed in simulation and replay.

Implement the DEV profile, validation, concise missing-item messages and packaging checks in CFG-01 through CFG-12. **Exit when** an incomplete DEV profile builds and reports missing fields safely, a mismatched package fails closed, and tests prove that zero, false and unknown remain distinct. Show that the packaged program starts from an empty working directory.

## M2 — First interactive drive

Build the smallest forward and reverse path using the production binding, command, Drive gate and SIM adapter. Follow SIM-01 and only the M2 row of [SIM-03](../2027-SystemCore-Foundation-v2.2.md#the-2d-drive-view). Keep detailed physics for M5. Use raw controller values to avoid applying a library deadband twice. Map a keyboard alternative into the same simulated controller path. Never add a bypass for keyboard input.

1. Use a scripted clock and synthetic inputs for the [DRV-04 example](coding-guidelines.md#example-acceptance-sequence-for-systemcore-drv-04). Test interruption, held demand and later recovery. Keep incomplete DEV inhibited.
2. Document the exact port mapping, keys, launch profile and how to open the Drive view in the robot README. Show motion from modeled state, requested versus simulated speed and the current blocking reason. Make the GUI useful without connected hardware.
3. Run [First successful drive](../README.md#first-successful-drive) under TEST-01. Have a fresh reader reproduce it. If headless, finish the automated tests, record the live check as pending and leave the exact steps for the team's laptop.

Have the reader locate the binding, command, subsystem, speed setting and adapter without a walkthrough. Record the first detour on both the successful and blocked paths.

**Exit when** the scripted checks, visible drive exercise, independent reader exercise and [complexity review](coding-guidelines.md#complexity-review) pass. Keep dependent acceptance pending until then. Continue unrelated work. This demonstration does not complete stage A.

## M3 — Complete drivetrain and driver controls

Extend the reviewed example to all four corners. Implement §4, including heading reference, speed selection, ramping, precision, directional pad and wheel lock. Connect the real adapter behind configuration and permission checks. Leave real motion inhibited without the required evidence.

**SIM-03.** Add the four-wheel view. Test a steering transition with different requested and simulated angles. Compare the same scripted run with rendering on and off, including disable and rearm.

**SW-03 scheduling check.** With the WPILib scheduler and simulated outputs, start from nonzero manual demand. Schedule a command requiring only a test subsystem. Verify it executes while Drive keeps its default owner and continues driving. Then schedule an interrupting test command requiring Drive. Verify same-cycle neutral, no retained request and DRV-04 rearm before new motion after control returns. This test grants no other command drive authority. Keep the test subsystem out of production.

**Exit when** automated checks demonstrate correct corner order, signs and units, field-relative commands at several headings, simultaneous inputs, combined translation and rotation limits, and ordinary stick release. Verify the ramp to zero drive with active azimuth hold. Verify D-pad ramp and immediate two-axis neutral on release. Separately test inhibition from nonzero demand. It bypasses the ramp and requests neutral on both drive and steering.

**Test beyond the fake adapter.** Use a desktop-only, complete in-memory test fixture shaped like DEV isolated from the real profile and SIM. Exercise the production request conversion and stop path using supported vendor simulation or a recorder at the final vendor call. Never package synthetic data or open real hardware. Check units, signs, control mode and device mapping where observable. Show a valid request reaches that boundary and inhibition replaces it with the reviewed SAFE-07 action. Returning early or sending Idle alone must fail. If the installed API cannot be exercised, mark that coverage blocked. Flag physical direction checks for commissioning.

## M4 — Complete safety, fault handling and power monitoring

Implement PWR-01 through PWR-03 and the DEV planning row of PWR-04. Run the non-replay desktop tests of PWR-06 now. M5–M6 complete drive replay and stage A. Keep M0’s minimal library round trip separate. Compare healthy commands with independently expected values. Leave PWR-05 as design guidance until mechanisms exist. Use M3’s working requests to test §5 and CFG-12 under load in fake hardware. Inject stale data, a controller reset, missing permission, a failed write and brownout. Inject one failed neutral write. Verify attempts to neutralize all eight reachable motors continue despite the failure, OUTPUT_FAILED latches and old demand cannot return. Compare a lost power distribution reading with a critical drivetrain fault. Check the SIM-03 display for each using these fixtures. No electrical physics model is needed yet.

**Exit when** each software fault test shows the required response, driver message and recovery, including interruption and failed recovery attempts. Run the Foundation demonstration and documentation checks above. Document the independent stop mechanism or outstanding gap and C2 measurement plan. If native expiration is unresolved, mark the production design provisional and block floor use. A scheduler test cannot establish what the motors do when Java freezes.

## M5 — Complete simulation, logging, replay and diagnostics

Run the integrated controls and faults against the §6 simulation. Compare estimated motion with independent simulated motion. Save an AdvantageKit log from the first disabled drive evaluation through driving, interruption and recovery. Replay it without live controls or device writes.

Retain SIM-03. Verify its displayed truth pose against the log and repeat the rendering-off comparison. Run the [Windows 3D drive exercise](../README.md#drive-in-3d-at-m5). Document the exact NetworkTables and log fields, module order, SIM starting frame, field origin, input mapping and log location in the robot README. Use one common display transform if the viewer and SIM frames differ. Verify forward, left and positive yaw before judging drift. Keep the keyboard option usable for turning and POV. Record the interactive result separately from scripted tests.

**Exit when** the live 3D and playback checks pass, the replay matches TEST-01, a missing cycle is detected, the driver can identify a failed corner from the displayed reason, and desktop tests cover unavailable logging and disconnected viewers. Link the log, comparison and telemetry guide. Separate desktop timing results from target measurements.

## M6 — Check integration and specification coverage

Start from a clean checkout of the integrated revision. Compare manual and imported configurations under TEST-01. Run the build and test procedure in coding guidelines §7. Complete stage A and the desktop portions of TEST-01 and TEST-03. Track floor stopping distance and installed Driver Station edge verification as physical checks. Keep affected speed increases blocked until verified. Check DOC-01 coverage, render all views due for this delivery, verify links and compare guides with actual messages and tests. Prepare hidden desktop cases for M7. Check the report for skipped cases and exercise the packaged application.

**Exit when** every applicable requirement through M6 has a linked implementation and passing desktop evidence or a clearly identified physical procedure for a hardware-only check. Resolve unexplained failures, coverage gaps and conflicts before claiming stage A. Record the highest supported commissioning stage separately.

## M7 — Prepare students and the commissioning team

Give a fresh reader the M6 revision and robot project instructions. Check the walkthrough, troubleshooting, log retrieval and rollback instructions against that revision. Run the integrated handoff review including the blind cases and offline pit check in coding guidelines §8. Use a reader who has not seen the answers. After corrections, repeat affected M6 checks and review the revised package. Record actual student results for TEST-04 separately.

**Practice software package ready** requires M0–M6 acceptance, passing guide exercises and independent confirmation that the exact build, open measurements, stop procedures and next permitted checks are discoverable. List physical checks separately. Record **student handoff pending** until a student traces one movement and diagnoses a missing corner from driver messages and a log (TEST-04). Only then mark the student handoff accepted. An agent review cannot supply this evidence. Use CFG-07 to distinguish disabled discovery, powered checkout and integrated motion.

## When work cannot proceed as planned

- **Partial project.** Map existing work to these milestones. Reproduce the evidence and resume at the first gap. Preserve verified work.
- **Blocked stack.** Identify the failing probe and dependency. Continue independent requirements, configuration and test design. Track only current blockers until the validator runs. Leave dependent builds unverified.
- **Missing hardware.** Keep unknown values unset. Record the next measurement and revisit it when equipment or evidence changes. Continue desktop work without repeating answered questions.
- **Reviewer unavailable.** Mark the milestone **REVIEW PENDING**. Continue unrelated work and defer copying an unreviewed pattern.
- **Failing test.** Save the failing sequence, fix the cause and rerun the case and affected regressions. Keep both results.
- **Spec amendment.** Record conflicts in `DEVIATIONS.md`. Keep affected motion inhibited. On adoption, update the document bundle and revision together, identify changed requirements and reopen dependent tests, reviews and permissions.

## Leave a record for the next person

For each milestone use ACCEPTED only after its exit criteria and required reviews pass. Otherwise report the open checks and highest consecutive accepted milestone. A demo, a plan or a successful build alone is incomplete. Update the records in coding guidelines §8 with each change. In the milestone report, link requirement IDs to changed files, commands, expected and observed results, review findings and evidence for that revision. Separate software tests, simulation, replay and physical results. Mark unperformed checks **NOT VERIFIED** with the reason, next action and responsible person or team. State what can proceed safely today.
