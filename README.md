# BIOCORESpec

BIOCORESpec is Team 4564’s plan for building and testing the Java software that will drive our SystemCore robot in the FIRST Robotics Competition (FRC). It describes how the robot should respond to the driver, how students can test the software on a laptop, and what the team must verify before driving the real robot.

**This repository contains the design and instructions.** The Java code, wiring assignments, measurements and test results belong in a separate robot project.

[How the robot drives](docs/how-the-robot-drives.md) · [Read the robot specification](2027-SystemCore-Foundation-v1.9.md) · [Set up a project](#start-in-five-minutes) · [Agent instructions](#agent-instructions)

## What we’re building

We’re starting with a practice chassis that has four swerve modules. Each wheel can turn and drive independently, so the robot can move sideways while rotating. With field-relative driving, pushing the stick forward keeps the robot moving in the same direction on the field as it turns.

The first version covers driving, adjustable speed, position tracking and power protection. Students will be able to simulate the drivetrain on a computer and use AdvantageKit to record and replay what happened during a drive.

The goal is to reuse the software and tests on the competition robot. That robot will need its own measurements, calibration and safety checks. Vision, autonomous driving and other mechanisms come later.

Start with the **Foundation** for a working desktop drive. Choose **Practice** when preparing the chassis for commissioning. Choose **Competition preparation** when adapting proven work. The [delivery plan](docs/implementation-workflow.md#choose-a-delivery) lists what to demonstrate before moving on.

## Where to start

| If you want to… | Start here |
|---|---|
| Understand the controls or how the robot handles a fault | [Robot specification v1.9](2027-SystemCore-Foundation-v1.9.md), sections 4–6 |
| Measure the chassis or plan the wiring | [Hardware worksheets](2027-SystemCore-Foundation-v1.9.md#3-per-chassis-worksheet--dev), section 3 |
| Document the robot for students and pit crew | [Robot README diagrams, debugging and pit guides](docs/coding-guidelines.md#8-leave-the-next-student-a-usable-project) |
| Write or test robot code | [Implementation workflow](docs/implementation-workflow.md) and [coding guidelines](docs/coding-guidelines.md) |
| Check someone’s work | [Independent review checklist](docs/review-checklist.md) |
| Work with a coding agent | [Agent instructions](#agent-instructions) |

## Start in five minutes

You can start on a laptop before the chassis is assembled. Leave unknown measurements and wiring assignments blank. Use separate simulated values for desktop tests.

1. **Open the robot project.** Use an empty folder for a new project or open the existing project’s root folder. If `docs/biocore/` already exists, check that it contains `REVISION`, the README, the selected spec and the `docs/` folder with the agent prompts. If complete, skip to step 3. If anything is missing, restore it from the same commit before continuing.
2. **Save a copy of the design.** From one reviewed BIOCORESpec commit, copy `README.md`, `2027-SystemCore-Foundation-v1.9.md` and the entire `docs/` folder into `docs/biocore/` in the robot project. Save the full commit ID in `docs/biocore/REVISION`. This lets everyone work from the same version even when BIOCORESpec changes.

   <details>
   <summary>Show the commands for step 2 · Git Bash, macOS or Linux</summary>

   Run this from the robot project folder. The command assumes the robot folder and a local copy of BIOCORESpec share the same parent folder. In BIOCORESpec, select the reviewed commit first. This copies tracked files from the commit and stops if the destination exists.

   ```bash
   (
     set -eu
     set -o pipefail
     source_dir=../BIOCORESpec
     revision=$(git -C "$source_dir" rev-parse --verify HEAD)
     mkdir -p docs
     mkdir docs/biocore
     git -C "$source_dir" archive "$revision" README.md 2027-SystemCore-Foundation-v1.9.md docs |
       tar -x -C docs/biocore
     printf '%s\n' "$revision" > docs/biocore/REVISION
   )
   ```

   Check that REVISION matches the selected commit and that both `docs/biocore/README.md` and `docs/biocore/docs/agent-prompts.md` exist. If the copy failed, inspect the partial directory before trying again.

   </details>

3. **Start coding.** Follow the [implementation workflow](docs/implementation-workflow.md) from M0 to check the tools and set up a Java project with WPILib, the FRC programming library. If you’re using an agent, follow the instructions below instead.

**Before moving hardware**, follow section 7 of the [specification](2027-SystemCore-Foundation-v1.9.md). A successful build or simulation does not authorize driving. The team must test stopping and recovery on a secured chassis before floor tests.

## Agent instructions

### Starting an agent session

Complete [setup steps 1 and 2](#start-in-five-minutes) first. Open the agent in the **robot project**. For Practice, add “Target Practice” to prompt 1 or 2. For competition preparation use prompt 10. Use the table to choose a task, then paste the matching prompt from the project’s copy of `docs/biocore/docs/agent-prompts.md` into the session.

| Goal | Prompt |
|---|---|
| Build the Foundation or prepare for Practice | [1 · Build one delivery](docs/agent-prompts.md#1-build-one-delivery) |
| Pick up existing work | [2 · Continue implementation](docs/agent-prompts.md#2-continue-implementation) |
| Stop after a first desktop demonstration | [3 · Desktop demonstration](docs/agent-prompts.md#3-first-desktop-demonstration) |
| Adopt an updated specification | [4 · Apply a specification change](docs/agent-prompts.md#4-apply-a-specification-change) |
| Review, troubleshoot or prepare for competition | [Tasks 5–10](docs/agent-prompts.md) |

### Instructions for the coding agent

1. Check `docs/biocore/REVISION`. Read the bundled specification, coding guidelines, workflow and review checklist. Preserve existing work and flag conflicts.
2. Follow the selected task. Ask only for missing information needed now. Keep unknown hardware values unset and continue independent desktop work.
3. Test each behavior and arrange independent reviews at the required milestones. Report what passed, what remains unverified and what needs a person or the physical robot.
4. Keep this work on the desktop. Do not deploy, operate hardware or issue motion approvals.
5. Keep the copied documents under version control and exclude them from automatic formatting. When setting up a new project, add a link to this section in the robot project’s own `AGENTS.md` without replacing existing instructions. BIOCORESpec’s root `AGENTS.md` is for maintaining this documentation repository only.
