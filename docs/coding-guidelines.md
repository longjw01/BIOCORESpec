# Coding guidelines for Team 4564’s SystemCore robot

These guidelines adapt [VectorSpec’s coding guidelines](https://github.com/longjw01/VectorSpec/blob/main/docs/coding-guidelines.md) for the [SystemCore drivetrain foundation v1.7](../2027-SystemCore-Foundation-v1.7.md). They apply to students, mentors and coding agents working on the robot implementation.

**The spec controls robot behavior, architecture, units, limits and acceptance.** Use this guide to make the implementation understandable and testable. If a requirement conflicts with the installed libraries or another requirement, record the affected IDs, evidence, impact and proposed resolution in the implementation’s `DEVIATIONS.md`. Keep affected motion inhibited and continue independent work. Resolve behavioral changes in the spec before relying on them.

**Must** marks a review requirement. **Should** marks a preference that can be set aside with a reason in the review. Prioritize safety, correct behavior, student understanding and ease of change, in that order.

## 1. Make one action easy to follow

Start with a question a driver might ask. *I pushed forward. Why did the robot stay still?* A student should be able to follow the answer from the controller sample through the decision to the final output and measured response.

```mermaid
flowchart TD
    A[Controller and sensor snapshots] --> B[Drive default command]
    B --> C[Driver intent]
    C --> D[Drive final safety check]
    A --> D
    D --> E[Drive IO adapter]
    E --> F[Reported targets and measurements]
    C --> G[Log]
    D --> G
    F --> G
```

This is a responsibility map. The implementation README must use the project's actual class names. A measurement comes from feedback and may arrive later than the request.

| Responsibility | Code boundary | Review question |
|---|---|---|
| Connect controls | RobotContainer and ordinary WPILib commands | Does the default command require Drive? |
| Make decisions | Small Java methods with explicit inputs, elapsed time and previous state | Can a student reproduce this decision with fake data? |
| Authorize outputs | Drive owns the final check and dispatch | What happens this cycle if the command disappears? |
| Communicate with devices | Real input/output (IO) adapters and their hardware setup | Can simulation or replay open a motor controller by accident? |
| Explain the result | AdvantageKit inputs, outputs and driver alerts | Can we distinguish a rejected request from a motor that failed to respond? |

**Must** keep one writer per actuator. No command, dashboard, logger or helper may bypass Drive. Keep Phoenix device types and vendor setup inside the hardware boundary. Keep generated vendor code isolated and document how to regenerate it. Never put an unreviewed second set of wiring assignments in generated code. Use the installed WPILib lifecycle and one scheduler. Avoid a second event system or a general framework for future mechanisms (SW-01, NEXT-02).

**Should** group code by responsibility. A small project can start with `Robot`, `RobotContainer`, `config/`, `drive/`, `drive/io/` and `power/` under its Java package. Keep tests in matching packages. Add a class when it gives a decision, device or state a clear owner. A wrapper that only forwards every call rarely helps a student.

## 2. Write Java a student can maintain

- **Must** name values by meaning and unit, such as `wheelSpeedMetersPerSecond` or `headingRadians`. Use typed quantities where the pinned API supports them. Identify the frame for every velocity and angle crossing a boundary.
- **Must** use one definition for each threshold and one enum for each set of states or fault codes. Prefer exhaustive switch expressions. Keep simultaneous fault causes separate from the one message displayed to the driver.
- **Must** explain each handwritten production class briefly. State its responsibility, which hardware or state it owns, relevant signs and zeros, and requirement IDs. Explain why a check exists, especially when removing it might appear harmless.
- **Should** use short methods, guard clauses, ordinary loops and named intermediate results. Split long methods by decisions a reader can name. Keep a coherent state transition together when splitting it would hide the order of operations.
- **Should** use the project formatter and the same check in continuous integration. Remove dead branches, stale comments and commented-out code. Keep generated files out of hand-formatting changes.

For example, a comment on DRV-04 should explain why the robot cares about packet identity.

```java
// A cached neutral packet cannot prove that the driver stayed neutral.
if (packetSequence == lastProcessedSequence) {
    return previousQualification;
}
```

This fragment belongs only in the neutral-sample accumulator. The enclosing control loop must still check connection, age, elapsed gaps, resets and output safety on every cycle. An early return from the entire loop could leave the previous motor request active.

## 3. Keep configuration and hardware separate

1. **Before hardware code**, check SYS-01 through SYS-05 against the actual release documentation. Record exact toolchain, image, firmware, libraries and evidence. Prove the selected APIs in a minimal project. Do not guess native CAN names, timestamps or vendor behavior from a different season.
2. **Before constructing devices**, validate the packaged profile and independent controller identity. Keep static initialization free of hardware access. Follow CFG-09 through CFG-12 for diagnostic builds, disabled setup and motion authority. No valid permit means no application motion.
3. **Keep one authoritative value per chassis.** Preserve unknown, zero and false distinctly. Store source, unit, status and revision. Generate the status report from the profile. Keep synthetic simulation values in desktop resources. Never transfer offsets or approvals between robots.
4. **At the hardware boundary**, convert units and signs once. Use the FL, FR, BL, BR order everywhere. Document encoder direction and which layer applies the offset. Verify configuration readback, device pairing, current protection and feedback mode after construction and resets (SAFE-08).
5. **When changing hardware or tuning**, identify the dependent checks that must be repeated. Record the reason and test result. Never edit a generated report to turn an unknown into a pass.

Keep blocking configuration, retries, file access and network waits out of periodic control. Measure loop timing and log load under OBS-04. Never silence an exception. Report the affected device, operation, status and recovery action. Rate-limit repeated messages while preserving transitions.

## 4. Review the whole control cycle

The following checks are mandatory for changes to drive behavior.

- Capture coherent timestamped inputs. Process AdvantageKit inputs before decisions. Pass time and raw button levels into the decision code. Use recorded time and mode in replay. No hidden reads of a clock, joystick, dashboard or mutable vendor object.
- Compute driver intent using DRV-01 through DRV-10. Keep manual forward separate from estimated pose. Phoenix owns the real estimator. Apply deadband, perspective, offsets and desaturation once each in their designated layers.
- The default command requests teleop drive. During neutral qualification it supplies fresh zero intent. Waiting for neutral must allow the timer to progress. Missing heartbeats, stale packets and held controls must never qualify as fresh neutral.
- Evaluate the final output gate every cycle, including interruption and absent-command cycles. Discard old demand and replace retained requests on inhibition. Ordinary stick release, X-lock and fault neutral have different steering behavior. Test each separately.
- Use the specified recovery for each cause. A heading discontinuity needs DRV-10 recovery. A missing dashboard or lost power-distribution telemetry alone must leave healthy manual drive available. Never add a universal reset button.
- Keep drive state, disabled selection and optional trial authorization separate. Driver rearm must never extend a trial deadline. Agent-generated configuration or a successful build cannot authorize a physical trial.

**Review trap.** A test that sees the Java code request zero proves only that Java requested zero. SAFE-05 and SAFE-07 require independent evidence of controller behavior during a frozen loop or communication loss. Record electrical output removal and physical coast separately.

## 5. Use logs to answer driver questions

Log raw input, shaped demand, active profile and caps, gate decision and reasons, dispatched request, reported targets and measured motion separately. Include timestamps, validity, device or corner and run metadata. Mark unsupported values unavailable. Never label an unobserved write successful. Keep the detailed signal list, units, source, update rates and freshness limits in `TELEMETRY.md`.

Follow OBS-01 through OBS-07. Keep control independent of storage and viewers. Replay must recompute decisions from original inputs starting at boot. Compare against recorded outputs. A log with missing cycles cannot establish equivalence. Simulation must model sensor response independently from commanded motion (SIM-01 and SIM-02).

## 6. Test the failure and the recovery

**Must** map each software-checkable requirement to a test or automated check. Include the ID in the test name or traceability entry. Use a fake clock, scripted IO and recorded outputs. No sleeps or live hardware in unit tests. Arrange the initial state, perform one action or sequence, then assert the outcome and any forbidden side effects.

| Example test | What must be observed |
|---|---|
| `drv04_cachedNeutralCannotArm` | Repeating one neutral packet for 250 ms never arms drive. Fresh packets spanning the required interval allow a new request on a later sample. |
| `drv07_checkoutPrecisionScalesOnce` | At steady full forward with precision and Checkout, the translation request is 0.175 m/s under the specified test caps. |
| `safe01_interruptionClearsDemand` | Start with nonzero output. Interrupt Drive, keep the stick held, and verify neutral at the adapter until fresh rearm and new input. |
| `cfg05_zeroIsDifferentFromUnknown` | A zero offset and false inversion survive save and reload. A missing required ID still blocks integrated drive. |
| `obs07_replayDetectsDroppedCycle` | Removing a sample marks the run incomplete even when the remaining output values match. |

Test just below, at and above thresholds, angle wrap, simultaneous controls and mode transitions. Include a positive case that drives through the actual bindings, scheduler, final gate and fake adapter. A program that always commands neutral can pass many fault tests. Run the full §7 acceptance cases as applicable. These examples cover only a subset.

In the **robot implementation repository**, use its checked-in Gradle wrapper and pinned Java environment. Run `./gradlew clean build` and `./gradlew test` (Windows PowerShell equivalents `.\gradlew.bat clean build` and `.\gradlew.bat test`). Verify tests actually ran by inspecting the report and skipped count. Record formatting, simulation and replay commands for the selected stack. Keep unit, integration, simulation, replay and physical results distinct. Report blocked or unperformed checks as **NOT VERIFIED** with the reason.

## 7. Leave the next student a working guide

The implementation README must explain setup from a clean checkout, controls, safety, configuration, simulation, log retrieval, troubleshooting and rollback. Include one stick-to-output walkthrough and a glossary. Keep two small Mermaid diagrams current with the code, one for control flow and one for enable, inhibition and recovery. Link to the following records in the implementation repository.

| Record | Minimum contents |
|---|---|
| `TRACEABILITY.md` | Requirement ID, implementation location, test or procedure, result and evidence link |
| `TELEMETRY.md` | Signal dictionary and how to diagnose one missing corner |
| `HARDWARE_COMMISSIONING.md` | Stage, profile revision, build, operator, expected and actual results, evidence and open holds |
| `docs/DEV-configuration-status.md` | Generated open fields and next actions for DEV, with a separate report for COMP when created |
| `DEVIATIONS.md` | Open conflicts, decisions, alternatives, consequences and resolution status |

Keep records in sync with the change. Link to measured evidence instead of copying configuration values into several documents. Keep credentials, network secrets and private contact information out of public commits.

## 8. Before requesting review

- [ ] The change has one purpose and cites the affected spec revision and requirement IDs.
- [ ] A student can trace the normal action and explain why the same action might be blocked.
- [ ] No extra actuator writer, guessed calibration, hidden clock, dashboard control or silent exception was introduced.
- [ ] The build and applicable tests passed with recorded evidence. Untested hardware and unresolved dependencies are clearly identified.
- [ ] Documentation, diagrams, configuration status and affected commissioning checks are current.
- [ ] The reviewer knows what changed, what could fail and how to restore a compatible build. Physical sign-off remains a separate supervised step.
