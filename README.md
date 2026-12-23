# BIOCORESpec • Team 4564

**Can you tell why a robot refused to move?** Our first exercise is to push a simulated joystick forward, interrupt the drive command and see why holding the stick cannot restart the wheels. A student should be able to find the decision in Java, see it in a log and test a change safely.

BIOCORESpec is the design and development guide for our SystemCore swerve robot in the FIRST Robotics Competition (FRC). **Build in a separate robot project.** This repository has no runnable robot program or Gradle wrapper.

[Start a project](#start-in-five-minutes) · [Choose an agent task](docs/agent-prompts.md) · [Check a milestone](docs/implementation-workflow.md) · [Review work](docs/review-checklist.md)

## What we are building

Our development chassis (DEV) starts with four steerable wheels, field-relative driving, adjustable speed, position tracking, power monitoring, diagnostics, simulation and AdvantageKit logging and replay. Field-relative means pushing forward keeps the same direction on the floor as the chassis turns. The power checks cover simultaneous motor loads and brownout recovery. See PWR-01 through PWR-06 before adding mechanisms. The plan puts the drivetrain and Pigeon gyro on native CAN 1 and the REV power distribution hub on CAN 0. CAN 2–4 stay reserved. No CANivore. Verify actual installation using spec §3.

The [VectorSpec review](https://github.com/longjw01/VectorSpec/blob/main/SIMPLIFICATION_REVIEW.md) found the same decisions being worked out in several places. That made it hard to tell which reading or rule caused an action. Here we test one complete example and have a fresh reader explain it before copying the design. Safety checks stay in place.

## Start in five minutes

The goal of setup is a robot workspace with one known set of instructions. No robot or measured dimensions are needed.

1. Open an empty directory for a **new robot project**, or open the root of an existing one. Save existing changes. If you already have a pinned copy, use [task 2 or 4](docs/agent-prompts.md) instead of replacing it.
2. From one reviewed BIOCORESpec commit copy the README, selected spec and whole `docs/` folder into `docs/biocore/` in that project. Keep the nested folders intact. Save the full source commit ID in `docs/biocore/REVISION`. Leave this repository’s maintenance instructions here.
3. Tell the robot project's contributors and agents where to find that bundle. Add a pointer to its root instructions without replacing existing rules. Keep the bundle under version control. Check the source revision before work begins.
4. Working with an agent? Copy [task 1](docs/agent-prompts.md#1-build-the-complete-robot-software) into a session opened in the **robot** workspace. For a short lesson use task 3. Working by hand? Follow [M0 and M1](docs/implementation-workflow.md) to check compatible tools and create or inspect the WPILib Java project. Check the template uses Team 4564 and the right Java compiler. Exclude the pinned bundle from formatters and verify it after project generation.

Suggested addition to the robot project's root `AGENTS.md` or contributor instructions

> Read `docs/biocore/REVISION` and the bundled README. Follow the pinned specification, coding guidelines, implementation workflow and review checklist. Preserve local changes. Report conflicting requirements before changing affected behavior. Desktop software work carries no authority to deploy or move hardware.

<details>
<summary>Optional first-time copy using Git Bash, macOS or Linux</summary>

Run from the robot project root with a clean BIOCORESpec checkout next door. First select the reviewed commit in that checkout. This copies tracked files from the commit and stops if the destination exists.

```bash
(
  set -eu
  set -o pipefail
  source_dir=../BIOCORESpec
  revision=$(git -C "$source_dir" rev-parse --verify HEAD)
  mkdir -p docs
  mkdir docs/biocore
  git -C "$source_dir" archive "$revision" README.md 2027-SystemCore-Foundation-v1.8.md docs |
    tar -x -C docs/biocore
  printf '%s\n' "$revision" > docs/biocore/REVISION
)
```

Check that REVISION matches the selected commit and that both `docs/biocore/README.md` and `docs/biocore/docs/agent-prompts.md` exist. If the copy failed, inspect the partial directory before trying again.

</details>

## Where to find an answer

| Question | Open |
|---|---|
| What must the robot do, and what measurements are missing? | [SystemCore v1.8](2027-SystemCore-Foundation-v1.8.md) §§1–3 for setup, §§4–6 for behavior, §7 for acceptance |
| How can a sophomore follow the code? | [Coding guidelines](docs/coding-guidelines.md) |
| Which software work comes next? | [Implementation workflow](docs/implementation-workflow.md) |
| How do we challenge a design and recheck fixes? | [Independent review checklist](docs/review-checklist.md) |
| How can I resume, diagnose a fault or adapt for competition? | [Ten agent tasks](docs/agent-prompts.md) |

## From laptop to chassis

```mermaid
flowchart TD
    A[Spec and coding guidelines] --> B[M0 and M1 • Check tools and setup]
    B --> C[M2 • Demonstrate and review one action]
    C --> D[M3 to M5 • Drive, safety and replay]
    D --> E[M6 and M7 • Audit and handoff]
    E --> F[Supervised commissioning with separate approvals]
    F --> G[DEV practice]
    G --> H[Reuse software and tests for COMP]
    H --> I[New profile and fresh commissioning]
```

**First example.** If the front-left encoder offset is missing, record `null` in the real profile. Zero might be a genuine measurement. The generated status report should identify the corner and next calibration step. Keep integrated motion inhibited. Use separate synthetic data to test driving on the computer.

Software milestones M0–M7 include tests, teaching comments and independent reviews. The first demo leaves more work. A software package can be ready while the student handoff is still pending under TEST-04. Check the final requirement map for passed tests, missing evidence and responsible people. A historical release table cannot establish current library compatibility. Check SYS-05.

**Physical work needs separate permission.** Use CFG-12 and all of spec §7. Stage A covers desktop checks. B is disabled discovery. C covers supervised individual devices. C2 proves integrated stop and recovery on a secured fixture. A logged zero alone cannot establish a physical stop. D and E cover approved floor checkout and measurements. F covers reviewed Normal practice. Never use this summary to authorize motion.

Once competition chassis (COMP) hardware is known, start fresh installation records and approvals under §8. Vision, mechanisms and autonomous motion require future work. Keep Full locked on COMP.

## New terms

- **WPILib** provides the programming tools and libraries used by FRC teams.
- **CAN** is a wired network for devices on the robot.
- **IO** means input and output. A fake IO adapter records requests without moving a motor.
- **SIM** means computer simulation. **Replay** runs decision code on recorded inputs.
- **Commissioning** means inspecting and testing the physical robot in controlled steps. Codes like CFG-04 identify requirements you can search for in the spec.

## Updating the design

Propose changes here with affected IDs, reasons and acceptance tests. Keep measurements and results in the robot project. Updating BIOCORESpec does not change a pinned robot project automatically. Use task 4 to adopt an approved revision.
