# Team 4564 robot coding guidelines

**For students, mentors and coding agents**

Write for a high-school sophomore who knows variables, loops, conditionals, methods and classes. Assume this is their first season using WPILib. A student should be able to predict what the robot will do, find the line that decides it, and safely change one behavior in simulation.

These are team-wide guidelines. Examples use [SystemCore v2.2](../2027-SystemCore-Foundation-v2.2.md). The selected robot specification governs behavior, safety, architecture and acceptance. Keep project-specific values there and in the approved configuration. If a requirement conflicts with another rule, show the conflict, keep affected motion inhibited and continue independent work. Never quietly change behavior to simplify code.

**Must** marks a condition for accepting the affected work. **Should** is a preference. Explain exceptions briefly in review. A requirement to keep code understandable never excuses deleting safety checks or hiding failures.

## 1. Start with a working example

Before building several subsystems or copying a design across the robot, implement one small behavior through the real software path on a computer. Write the following five answers in the change description. A few lines are enough.

| Question | Example for a driver pushing forward |
|---|---|
| What should the driver see? | Once armed in Checkout, full forward ramps toward the allowed speed. |
| What could prevent it? | The controller reconnected with the stick held. |
| Who makes the decision? | Drive checks whether the driver has returned to neutral before allowing motion. |
| What reaches the hardware boundary? | The fake adapter receives neutral until the required fresh inputs and new request arrive. |
| How can a student prove it? | Reproduce the sequence with a fake clock and inspect the decision reason and the recorded output. |

**Must** exercise the real binding, command, final safety decision and fake device adapter. Show successful action, rejection, recovery and interruption. Write the teaching comments and one readable test with this example. Apply the reader exercise in §6 before repeating the design. The author must use a separate reviewer under §6. Record a student exercise separately when students are available.

Keep edits focused. For a bug, reproduce it first. For a refactor, capture existing behavior before moving code. If the old behavior is wrong, explicitly separate the correction from the cleanup so reviewers can tell which results should change.

## 2. Make the decision easy to find

For the SystemCore example, IO means the input/output code that reads devices and sends requests. A fake adapter records what the program would send without operating hardware.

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

### Organize a command-based project

Use the selected [WPILib Commands v2 structure](https://docs.wpilib.org/en/stable/docs/software/commandbased/structuring-command-based-project.html) as a starting point. The following are team conventions under SW-02. Paths start inside the robot's Java package.

- Subsystem classes must live under `subsystems/`. Dedicated command classes must live under `commands/`. Group related files by mechanism as the project grows.
- Keep lifecycle and initialization in `Robot`. Wire subsystems, default commands and buttons in `RobotContainer`. Subsystems own output decisions. Keep each device adapter with its owner, including simulation implementations where practical.
- Give each setting one authoritative home. Keep measured robot configuration separate from desktop estimates. Remove unused generated examples after checking references. Preserve existing team functionality.

**Foundation example** — follow a forward request from the binding to Drive and its adapter.

```text
Robot.java
RobotContainer.java
commands/drive/TeleopDrive.java
subsystems/drive/Drive.java
subsystems/drive/DriveIO.java
subsystems/drive/DriveIOPhoenix.java
subsystems/drive/DriveIOSim.java
```

**Possible additions for a later robot** — create files only when the behavior exists.

```text
commands/elevator/MoveElevator.java
commands/arm/MoveArm.java
commands/sequences/PrepareToScore.java
subsystems/elevator/Elevator.java
subsystems/arm/Arm.java
```

These names illustrate one layout. Prefer a dedicated command for substantial behavior when it helps a student follow its requirements, execution and interruption. A simple action may use an inline command or a named subsystem factory. Avoid a class that only forwards a call.

**Who can still drive?** Suppose the driver steers while `PrepareToScore` coordinates Elevator and Arm. That composition should require Elevator and Arm, leaving Drive free for its default command. A later step requiring Drive in the same ordinary sequence would reserve Drive from the start. Ask the reader to predict that difference before running the test. See [WPILib command compositions](https://docs.wpilib.org/en/stable/docs/software/commandbased/command-compositions.html).

Separate requirements allow concurrent scheduling. Before moving an arm through the elevator's path, verify clearance from feedback, including when the arm is commanded alone. If one action ends early, the subsystem must still enforce its defined stop or hold. Follow SW-03 and NEXT-02.

### Follow one scheduler cycle

1. Capture inputs and process logged values. Start with no intent for the new cycle.
2. Run the WPILib scheduler once. The command submits this cycle’s request. Interruption invalidates it even if the command already ran.
3. After scheduling, Drive checks current ownership, freshness and safety before dispatch. It also runs when no command submitted a request. Record the decision and separately record available device feedback.

Check this order against the selected WPILib lifecycle. Subsystem periodic callbacks can run before command execution. Putting the only final check there risks using the previous request in this cycle. Putting it inside the command skips the check when the command is absent. Test cancellation after submission but before dispatch and verify neutral in that same cycle.

### One place answers each question

- **Who owns this motor?** One subsystem owns the actuator. WPILib commands declare which subsystems they need. Commands request actions through their owner. Only the hardware adapter talks to the motor controller.
- **Who wins when two buttons are held?** One named method or small table expresses priority. Test conflicts in both press orders and on the same input sample. Never rely on which binding was registered first.
- **What are we trying to do?** Compute a target once from the same set of inputs for that decision. Pass the result to the code that uses it. Give measurements, targets, requests and confirmed device responses distinct names.
- **Why did it stop?** Record the reason where the decision is made. If a later safety check rejects the request, keep both the original intent and the final reason. The dashboard displays these facts. It must never reconstruct them by running its own version of the rules.
- **What happens next loop?** Give each timer and remembered state one owner. Show when it starts, clears, expires or survives a mode change. Use a named enum for mutually exclusive steps. Keep independent faults visible together.

**Do keep independent protection.** A motor controller's current limit and the application's decision to inhibit a faulted module protect against different failures. They are not duplicate logic. Recheck time-sensitive safety conditions at dispatch. Distinguish a deliberately newer reading from accidentally reading the same source twice.

### When to add a class

Start with a named method in the class that owns the decision. Extract a class when it owns a distinct piece of state, isolates hardware, implements a meaningful calculation that deserves its own tests, or removes duplicated behavior with the same rules. Explain its job in one sentence using robot terms.

| Proposed change | Review decision |
|---|---|
| Provide real, simulated and replay versions of drive IO | Keep the boundary. Students can test the same control code without motors. |
| Add a helper whose only job is copying fields into another object with the same meaning | Remove it unless a real boundary requires the conversion. |
| Start a sensor record with zeros and fill in missing measurements later | Reject it. Represent missing or stale feedback explicitly at the source. |
| Merge all decisions into RobotContainer to reduce file count | Keep RobotContainer focused on wiring controls and dependencies together. |
| Give a one-line angle calculation a named helper with wraparound tests | Keep it if the name explains a sign or frame convention that is easy to get wrong. |
| Build a generic mechanism framework because the next robot may need it | Wait for a real mechanism and its requirements. |

**Review signal.** If the reader follows several methods that only rename, forward or unpack the same value, try removing one. If a method mixes reading devices, setting priorities, calculating targets and sending outputs, separate those jobs. Neither file count nor line count measures understanding.

## 3. Write Java students can explain

**Use straightforward Java inside WPILib’s command-based structure.** Keep one scheduler. RobotContainer connects controls, commands request actions, and subsystems own outputs. A reader should be able to follow one cycle from top to bottom. If a more advanced Java feature makes the code clearer, show the simpler alternative in review and explain the tradeoff.

- Use ordinary conditionals, loops and named local variables first. Explain unfamiliar WPILib command callbacks where they run. Prefer a direct expression when a chain of streams, nested lambdas or generic types would require a Java lesson to understand a drive decision.
- Give the main method a clear sequence. Keep helpers close to their caller. Around 25 lines, ask whether the method has two jobs. Above 50 lines or three nested branches, try a simpler version during review. Keep a coherent sequence together if splitting it makes ownership harder to see.
- Name quantities with units or use typed units. Include the frame when direction matters. Prefer `robotForwardMetersPerSecond`, `headingRadians` and `hasFreshHeading` to `value`, `angle` and `ok`. Explain positive direction and zero at the conversion.
- Use one home for each hardware assignment, threshold and tunable. Avoid unexplained numbers, strings for states, mutable global flags and speculative options. Format consistently with the project's formatter.
- Keep safety decisions visible. A helper named `process()` hides the work. A method named `canResumeDrive()` should answer that question without sending a motor request or clearing a fault.

## 4. Comments are part of the implementation

**Teaching comments are required as part of implementation.** Explain the robot first. Teach the Java or library concept needed to follow the next decision. Assume basic Java knowledge. Skip explanations of ordinary assignments and loops.

For example, when introducing a default command, explain that WPILib schedules it when the subsystem is free. That explains why letting go of a different command can bring joystick control back, and why Drive must check for fresh neutral input after interruption.

**Write comments with the code.** Include handwritten tests, simulation, setup and configuration tools. Review comments in the same change. Generated files should have regeneration instructions alongside them.

| Where | What the reader needs |
|---|---|
| Top of a handwritten class | What part of the robot it handles, what it owns, and where to look next. Include relevant requirement IDs where behavior is implemented. |
| A method with surprising effects | What calls it, what it changes, and what happens on failure or interruption. |
| A control decision | Why the order matters, what physical problem it prevents, and what lets the driver try again. |
| A calculation or hardware conversion | Units, sign, frame, zero point and the reason for any unusual conversion. |
| An unfamiliar library feature | A short explanation in team language. Link the version-appropriate official documentation where it helps. |
| A test with several steps | The driver action or robot failure being recreated and why the final check matters. |

**Example from a reconnect check**

A comment that repeats the code

```java
// Return false if the packet is the same.
if (packetNumber == lastPacketNumber) {
    return false;
}
```

A comment that explains why the helper checks packet identity

```java
// The robot loop can read the same controller packet more than once.
// Counting it twice could let us resume driving without new evidence
// that the driver kept the sticks centered.
if (packetNumber == lastPacketNumber) {
    return false;
}
```

This helper only determines whether a sample is new. The caller must still check signal age, connection and safe output every cycle. Returning from the entire drive loop here could leave a previous request active.

**Example of a physical reason worth preserving.** Explain beside the rearm check why holding the stick through a controller reconnect must never restart the robot. Link the test that proves the driver has to release it first.

**Review each explanation against the code.** If a comment says “the motor stopped” when the code only sent a request, fix it. If a paragraph is needed to decode three nested conditions, simplify the conditions first. Avoid comment quotas, line-by-line narration, stale TODOs and repeating constants that will drift.

## 5. Build for the actual robot

1. **Read inputs deliberately.** Keep a coherent set of readings for each decision with source time, units and validity. Never turn missing data into a plausible zero. Use elapsed time from a supplied clock or recorded timestamps. Preserve freshness checks for independently updated devices.
2. **Respect the control loop.** Keep sleeps, waiting loops, blocking configuration, network waits and file writes off the periodic control path. Configure devices during approved setup, check actual applied settings and repeat required checks after a reset. Measure loop timing under load.
3. **Plan every exit.** Define ordinary release, interruption, disable, stale demand, partial device failure and recovery. A default command can drive during teleop when the spec permits it. The final output check must still run without a command. A frozen application requires independent stop protection and physical evidence.
4. **Keep faults local to their dependencies.** A stale steering reading can invalidate the entire drivetrain. A missing viewer alone should leave healthy manual drive available. Preserve every cause, show the driver the most useful action and follow the specified recovery. Never catch and ignore a device error.
5. **Make diagnosis possible.** Log input, selected owner, target, permission, final request and measured response separately. Mark unavailable feedback unknown. Separate a command acknowledgment from later evidence of actual motion.
6. **Use existing library responsibilities.** For SystemCore v2.2, Phoenix owns the real pose estimator. AdvantageKit records inputs and decisions. Replay uses the recorded inputs to recompute application decisions. Simulation models physical response independently. Keep real hardware closed in desktop modes.
7. **Keep installation data honest.** Follow the selected profile and [worksheet](drive-worksheet.md). Unknown wiring stays unknown. Never borrow another chassis's offsets, manufacture an approval, or make an incomplete real profile appear ready by substituting simulation values.

### SystemCore implementation checks

1. **Before hardware code**, check SYS-01 through SYS-05 against the actual release documentation. Record exact toolchain, image, firmware, libraries and evidence. Prove the selected APIs in a minimal project. Do not guess native CAN names, timestamps or vendor behavior from a different season.
2. **Before constructing devices**, validate the packaged profile and target under CFG-11. Keep static initialization free of hardware access. Follow CFG-09 through CFG-12 for diagnostic builds, disabled setup and motion authority. No reviewed motion limit means no application motion.
3. **Keep one authoritative value per chassis.** Preserve unknown, zero and false distinctly. Name units. Record calibration provenance once. List only actionable gaps under CFG-06. Keep synthetic simulation values in desktop resources. Never transfer offsets or approvals between robots.
4. **At the hardware boundary**, convert units and signs once. Use the FL, FR, BL, BR order everywhere. Document encoder direction and which layer applies the offset. Verify configuration readback, device pairing, current protection and feedback mode after construction and resets (SAFE-08).
5. **When changing hardware or tuning**, identify the dependent checks that must be repeated. Record the reason and test result. Never mark an untested change verified.

The following checks are mandatory for changes to drive behavior.

- Capture coherent timestamped inputs. Process AdvantageKit inputs before decisions. Pass time and raw button levels into the decision code. Use recorded time and mode in replay. No hidden reads of a clock, joystick, dashboard or mutable vendor object.
- Compute driver intent using DRV-01 through DRV-10. Keep manual forward separate from estimated pose. Phoenix owns the real estimator. Apply deadband, perspective, offsets and desaturation once each in their designated layers.
- The default command requests teleop drive. During neutral qualification it supplies fresh zero intent. Waiting for neutral must allow the timer to progress. Missing heartbeats, stale packets and held controls must never qualify as fresh neutral.
- Evaluate the final output gate every cycle, including interruption and absent-command cycles. Discard old demand and replace retained requests on inhibition. Ordinary stick release, X-lock and fault neutral have different steering behavior. Test each separately.
- Use the specified recovery for each cause. A heading discontinuity needs DRV-10 recovery. A missing dashboard or lost power-distribution telemetry alone must leave healthy manual drive available. Never add a universal reset button.
- Keep disabled speed selection separate from drive arming. Enforce the reviewed CFG-12 profile limits. A successful build cannot authorize motion.

Follow OBS-01 through OBS-07. Keep control independent of storage and viewers. Replay must recompute decisions from recorded inputs starting at the OBS-07 drive boundary. Compare against recorded outputs. A log with missing cycles cannot establish equivalence. At M2 show motion from the simple SIM-01 model. Follow the [SIM-03 visual example and milestone checks](../2027-SystemCore-Foundation-v2.2.md#the-2d-drive-view). Keep rendering read-only. For example, hold the steering target fixed while the simulated wheel turns toward it. The stripe should follow the changing wheel angle. Expand that adapter to full SIM-02 physics at M5. Keep measurements independent of requests throughout.

## 6. Require independent simplicity and readability reviews

Use the [independent review checklist](review-checklist.md) for review timing, independence, evidence and rechecks. The exercise below tests whether a new reader can follow the code. A test suite alone cannot measure that.

### Complexity review

Before expanding M2, have the independent reader trace one successful and one rejected forward request. List files and classes visited, who decides permission, where the motors are written and where to adjust a speed setting. Disable optional diagnostics in the test. Verify healthy drive remains available. Ask which layer could be removed and what behavior or testing boundary would be lost. Consolidate duplicate rules and pure forwarding, then repeat the trace. Record the first detour and the reason for any extra layer. File counts inform discussion without a quota.

### Reader exercise

Use the full exercise for the first working example and when introducing a new control pattern. For a small behavior change, repeat only the affected task. For wording or formatting changes, verify accuracy without repeating the exercise.

Give a fresh reader the normal project entry point, source, comments and tests. Let them use the IDE. Withhold the author's walkthrough and expected answers until after their first attempt. Ask them to do three jobs.

| Job | Example | Evidence |
|---|---|---|
| Predict | Push forward, lose the controller, then reconnect while holding forward. What happens next? | Reader predicts the output and points to the condition that permits recovery. |
| Diagnose | The driver is asking for motion, but the robot stays still. How would you distinguish waiting for neutral from a bad module? | Reader locates the final reason and the relevant sensor or controller input. |
| Change | In a disposable desktop exercise, change a simulated speed limit. Which test should change, and which safety check must still pass? | Reader finds the authoritative setting, predicts the effect and verifies it without altering a real profile. |

If the reader gets lost, record the first wrong turn. A misleading name calls for a rename. Two competing answers call for simpler logic. An unfamiliar physical concept calls for a teaching comment. Fix the smallest cause and retry the affected task before copying the pattern. Never coach a reader through the task and record it as independent.

**Record the reader type** as student, experienced reviewer or coding agent. A model can flag confusing code. A successful model review cannot establish sophomore comprehension. If no student is available, mark student comprehension **NOT VERIFIED** and continue the software review. When comparing revisions, use the same tasks and starting information. Record hints and wrong turns alongside correct answers.

## 7. Test behavior and leave useful evidence

- Write named tests around driver-visible outcomes. Link each software-checkable requirement to a test or automated check. Keep test setup understandable. Script time and device responses. Never sleep in a test to wait for a transition.
- Test immediately below, at and above a threshold. Include held controls, simultaneous actions, interrupted commands, disable and re-enable, stale feedback and recovery. Include a successful request so an always-neutral implementation fails.
- For changes involving priority or timing, write a short sequence before coding. Check the actual request at the fake adapter as well as the reason reported. Preserve the distinction between rejected writes, thrown errors and absent feedback.
- When replacing a large test wrapper, map every unique case to a named test before deleting the old checks. A rising test count alone cannot prove coverage.
- In the robot project, run the pinned Gradle wrapper's clean build and tests. Inspect executed and skipped results. Report cached results accurately. Keep failures and reruns visible. Isolate simulator runs that compete for shared desktop resources.
- Record software checks, simulation, log replay and physical tests separately. Mark unperformed checks **NOT VERIFIED**. Passing code review cannot authorize motion.

In the **robot implementation repository**, use its checked-in Gradle wrapper and pinned Java environment. In VS Code PowerShell run `.\gradlew.bat clean build` and `.\gradlew.bat test`. Verify tests actually ran by inspecting the report and skipped count. Record formatting, simulation and replay commands for the selected stack. Keep unit, integration, simulation, replay and physical results distinct. Report blocked or unperformed checks as **NOT VERIFIED** with the reason.

### Example acceptance sequence for SystemCore DRV-04

| Event | Expected result at the drive adapter |
|---|---|
| Begin armed and issue a valid forward request | Nonzero demand after the ramp starts |
| Disconnect the controller | Neutral on detection. Previous demand discarded. |
| Reconnect with the stick held | Remains neutral |
| Read one cached centered packet repeatedly for 250 ms | Still neutral. Repeated reads do not prove continuing input. |
| Restore healthy conditions and supply distinct fresh neutral packets spanning 250 ms with valid command heartbeats | Neutral throughout qualification |
| Supply a new valid forward request on a later sample | Drive can ramp up again if every other gate passes |

## 8. Leave the next student a usable project

Use this schedule for all requirements below. Extend the same files as behavior ships. Link files when they exist and mark the remaining work by delivery.

| Delivery | Required evidence |
|---|---|
| Foundation | README with architecture, cycle and data flow plus a safety recovery diagram. Start DEBUGGING.md with build, no-drive and reconnect checks. Include the signal names needed for diagnosis. Run the M2 reader exercise and demonstrate a safe recovery from a disconnected controller. |
| Practice | Add the drive, power and replay paths, combined with existing diagrams when clear. Map hardware when wiring is known and verify it before powered checkout. Cover current symptoms, all project records and the offline pit guide. Run two blind cases, a missing corner and a brownout trip, plus the offline check. |
| Competition preparation | Verify all eight views, all symptom entries and all six blind cases on the current revision. Extend coverage to any new features. |

Keep configuration, approval, safety and test evidence from the moment each check applies.

The robot project's README must help a new student build, simulate and trace one action from input to feedback. Include a short “I want to change…” table with actual file paths. Explain the controls, modes, owner priorities, safety behavior and troubleshooting. Link to the detailed reference material instead of copying it into several documents.

Near the top, link directly to `DEBUGGING.md`, `PIT_GUIDE.md`, `TELEMETRY.md` and `HARDWARE_COMMISSIONING.md` in the robot repository root. Keep versioned instructions for configuration, calibration, commissioning, telemetry, log retrieval, rollback and known limitations. Link decisions to their reasoning and tests. Define unfamiliar terms on first use.

### Show how the robot works

Use GitHub-compatible Mermaid in fenced `mermaid` blocks. Keep the first three diagrams in the robot README. Link directly from that README to the other five views if they need more space. A single diagram may cover two views when both paths stay easy to follow.

| View | What a student should be able to trace |
|---|---|
| Architecture | Follow a flowchart from controls through command and subsystem owners to device adapters. Show which parts change in SIM. |
| One robot cycle | Use a sequence diagram for the nominal 20 ms loop. Show input capture, scheduler, final safety check after the scheduler, dispatch and when feedback becomes available. |
| Data flow | Follow controller and sensor values through a decision to the motor request. Show where actual measurements return and where to compare requested and measured motion. |
| Drive | Trace stick axes through deadband, speed selection, ramping and coordinate conversion to the drivetrain request in actual execution order. Mark units, frame and vendor boundaries. |
| Safety | Use a state or sequence diagram for the hardest recovery. Show the veto, neutral output, what must clear and when a fresh request can move the robot again. |
| Power | Trace measurements, warning, confirmed trip, protection and recovery. Show what the driver sees and which conditions change output. |
| AdvantageKit | Follow live inputs into the log and recorded inputs back through decisions during replay. Mark recorded pose, recomputed outputs and the hardware boundary. |
| Hardware | Map SystemCore native CAN buses and PDH power branches separately to the Pigeon, module controllers, motors and sensors. Link the wiring record. Mark unknown connections pending. |

Give each diagram a plain-English explanation and links to the relevant source files or wiring record. Use real class, method and state names where applicable. Aim for about 15 nodes or fewer per diagram. Split crowded diagrams. Add diagrams for mechanisms, complex states and coordinated actions as those features ship. Update affected diagrams, links and guides in the same pull request. Check rendering in GitHub or a compatible renderer and walk the arrows against code and tests.

### Help a student debug

Organize `DEBUGGING.md` by what the student observes. Give each symptom an obvious entry point. Shared checks can be linked.

- **Starting up** — build fails, deployment fails, robot will not enable, or SIM works but hardware does not.
- **Driving** — enabled but no motion, slow drive, wrong direction, unexpected spin, one bad module, or drift at rest.
- **Sensors and power** — incorrect heading or odometry, intermittent CAN, missing PDH data, or brownouts.
- **Visibility** — dashboard data or logs missing.

For each symptom, give the immediate safe action, then rank likely causes by how common and easy to check they are. Name exact driver messages, indicators, log keys or commands as applicable. Explain healthy values with units or expected behavior. Link the responsible files and methods. Give a correction, a safe verification step and a clear point to stop and ask a mentor. Distinguish missing data from a healthy zero.

Use Mermaid decision trees for branching diagnoses, including enabled but no motion. Show how to separate missing input, rejected demand, inhibited output and missing feedback. Disable and secure the robot before inspection. Isolate power before touching wiring. Never bypass protection or authorize movement from a guide.

### Help the pit crew act quickly

Keep `PIT_GUIDE.md` to one or two printed pages. Write for drivers and pit crew without a laptop full of source code. Include immediate stop conditions, visible symptoms and messages, safe checks in order, what evidence to save and when to call a mentor. Include loss of drive, unexpected motion, CAN or module faults and power trouble. Make critical instructions usable offline without opening links. Point to the longer guide for follow-up. Keep commissioning authority with the team under the spec.

### Test the guides on desktop

At integrated review, have the author or test harness prepare the cases due above as separate, shuffled SIM runs with hidden answers. Use synthetic configuration and fake devices only. For the complete set cover a wrong CAN ID with a missing corner, disconnected gyro, missing or invalid encoder offset, unapproved speed profile, disconnected controller and simulated brownout trip. Inject the trip indication explicitly and compare with a voltage warning alone. Check the actual specified response for each case, including any permitted fallback.

An independent reader starts at the robot README with only the guides, driver messages and logs. Withhold injection details, source and hints until they record the likely fault area, evidence, safe next check and stop or recovery decision. Accept a safe way to distinguish plausible causes when observations cannot identify one cause. Never claim a missing device proves a wiring error. Check the answer against the hidden case. Record each result, first wrong turn and hints. Fix misleading instructions or missing diagnostics and repeat failed cases blind with fresh examples. Require all cases due to pass unaided. Print or preview the pit guide and use it offline for a stop decision. Record actual student TEST-04 evidence separately.

### Project records

For SystemCore, maintain these records in the implementation repository.

| Record | Minimum contents |
|---|---|
| `DEBUGGING.md` | Symptom index, decision trees and verification steps |
| `PIT_GUIDE.md` | Offline triage and escalation |
| `TRACEABILITY.md` | Requirement ID, implementation location, test or procedure, result and evidence link |
| `TELEMETRY.md` | Signal dictionary and how to diagnose one missing corner |
| `HARDWARE_COMMISSIONING.md` | Stage, profile revision, build, operator, expected and actual results, evidence and open holds |
| Selected chassis profile | Imported or manually entered settings, units and applicable motion limits. Keep calibration evidence with the checklist. |
| `DEVIATIONS.md` | Open conflicts, decisions, alternatives, consequences and resolution status |

Keep records in sync with the change. Link to measured evidence instead of copying configuration values into several documents. Keep credentials, network secrets and private contact information out of public commits.

### Before submitting a change

Apply the checks relevant to the change.

- [ ] The change description names the behavior, applicable requirements and reason for the change.
- [ ] One clear place decides priority. The final safety check can still veto motion.
- [ ] Required independent milestone reviews are recorded. Blocking findings have been fixed and rechecked.
- [ ] The comments explain the physical reason or timing trap and agree with the code.
- [ ] Tests show successful behavior, failure and recovery at the correct boundary.
- [ ] The change updates affected documentation and records remaining hardware checks.

---

### Common mistakes and how to catch them

| What made changes hard | Prevention | Check |
|---|---|---|
| Placeholder readings mixed with measured values | Mark validity at the source | Test missing data alongside genuine zero |
| Several paths calculated the same target or reason | Compute once and log the final decision | Compare the displayed reason to the adapter result |
| Readers had to chase state through wrappers | Put ownership and transitions in one discoverable place | Record the first wrong turn in §6 |
| Comments needed a late project-wide rewrite | Explain physical reasons alongside new code | Have a fresh reader predict behavior before scaling |
| Broad test wrappers hid individual failure cases | Map named scenarios before refactoring | Preserve historical cases and compare outputs |
| Mock success could conceal unverified calibration | Keep physical evidence separate | Show what remains blocked in the handoff |
