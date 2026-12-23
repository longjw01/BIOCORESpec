# BIOCORESpec

Team 4564’s starting point for a Java swerve drivetrain on the FIRST Robotics Competition (FRC) SystemCore controller.

**Start here if you’re building the practice chassis.** This repository contains the requirements and coding guidelines. Build and test the robot software in a separate WPILib project. There is no robot program or Gradle wrapper to run here.

| Document | Use it to answer |
|---|---|
| [SystemCore drivetrain foundation v1.7](2027-SystemCore-Foundation-v1.7.md) | What should the robot do? Which measurements are missing? What must pass before it moves? |
| [Coding guidelines](docs/coding-guidelines.md) | How should we organize, explain, test and review the Java implementation? |

## What we’re building first

The first milestone is a driveable development chassis (**DEV**) with field-relative driver control, adjustable speed, odometry, power monitoring, fault diagnostics, desktop simulation and AdvantageKit logging and replay. Odometry estimates where the robot has moved using the wheels and gyro.

The team plans four new swerve modules with Kraken X60 drive motors, Kraken X44 steering motors and CANcoders. The drivetrain and Pigeon gyro share native SystemCore CAN 1. The REV power distribution hub uses CAN 0. CAN 2–4 are reserved for expansion. No CANivore is planned. Confirm the actual installation using §3 of the spec.

Vision, mechanisms and autonomous motion are future work. The competition chassis (**COMP**) can reuse the software and tests. It needs its own wiring record, measurements, calibration and approvals.

## How to use these documents

1. **Choose a revision.** Give the implementation team both linked files from the same Git commit. Record that commit in the robot project. A later change here does not automatically update the robot.
2. **Start the configuration interview.** Read §1, especially CFG-04, then open the §3 worksheets. Ask only for unresolved items relevant to the current stage. Keep chassis answers in the robot project’s `config/DEV.json`. Leave unknown dimensions, IDs and offsets unset. Zero and false can be real answers.
3. **Check the software stack.** Follow §2 before choosing versions. Its release table is a historical checkpoint. Verify the installed board, image, Driver Station, WPILib, Phoenix and AdvantageKit together. Record blockers and continue independent desktop work.
4. **Build one path end to end.** Use §§4–6 and the coding guidelines. Start with a simulated controller sample, follow it through Drive to fake hardware, and inspect the logged decision. Demonstrate both a valid request and an inhibited request.
5. **Review the first working example before repeating it.** Use straightforward Java and write teaching comments with the code. Follow the [independent review procedure](docs/coding-guidelines.md#6-require-independent-simplicity-and-readability-reviews) for the first example, major control changes and integrated handoff. Record actual student feedback separately from coding-agent reviews.
6. **Collect evidence.** Use §7 for acceptance, record results by requirement ID and list missing evidence. Use §8 when adapting the project for competition.

For example, if the front-left encoder offset is unknown, leave it blank in the worksheet and use `null` in the real profile. The generated status report should name that corner and the calibration step. Desktop simulation can continue with separate synthetic values. Integrated drive stays inhibited.

## First task for a coding agent

Open the robot implementation workspace and make both documents available there. Copy this prompt into the coding session.

```text
Read the Team 4564 SystemCore foundation v1.7 specification and coding
guidelines in full. Record the source revision. Work on DEV stage A only.

Inspect the existing project and available configuration evidence.
Start the CFG-04 interview with the first small group of unresolved
questions. Preserve unknowns and continue independent desktop work.
Check SYS-05 and report which dependencies are verified or blocked.

Implement a first desktop slice using the production decision path with
fake IO. Show that an incomplete DEV profile blocks integrated drive,
a separate SIM fixture can drive after neutral qualification, and an
interrupted command cannot resume a held request. Add repeatable tests.

Use straightforward Java inside WPILib commands. Write comments that
explain unfamiliar concepts and why the robot behaves this way.
Before copying this design, have an independent reviewer follow the
request, diagnose a blocked output and locate a safe simulation change.
Follow section 6 of the coding guidelines. Fix and recheck blocking
findings. If review is unavailable, mark the milestone REVIEW PENDING.
Do not claim student comprehension from an agent review.

Report changed files, requirement IDs, commands run, results, missing
evidence and remaining stage A work. Do not deploy, move hardware,
invent calibration values or issue motion approvals.
```

## When can the robot move?

| Stage | What happens |
|---|---|
| A | Build, test, simulate and replay on a computer. |
| B | Inspect wiring and discover devices with the robot disabled. |
| C | Check individual modules with supervised vendor tools on a secured chassis. |
| C2 | Check integrated behavior on a secured fixture. Prove stops and recovery, including a frozen control loop. |
| D and E | After C2 passes, perform approved low-speed floor tests and characterize the chassis. |
| F | Practice at reviewed Normal limits and demonstrate diagnosis and rollback. Full speed requires separate evidence and approval. |

**A passing build does not authorize motion.** Use CFG-12 and the complete §7 procedure for entry conditions and sign-off. A log showing zero demand cannot prove the wheels stopped.

## Updating the documents

Keep shared requirements here and robot-specific evidence with the implementation. When proposing a behavior change, identify the affected requirement IDs, explain why the change is needed and update the acceptance cases. Keep the guide and README aligned with the selected spec. Record unresolved conflicts before implementing affected behavior.
