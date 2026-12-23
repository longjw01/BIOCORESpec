# BIOCORESpec

BIOCORESpec is Team 4564’s plan for building and testing the Java software that will drive our SystemCore robot in the FIRST Robotics Competition (FRC). It describes how the robot should respond to the driver, how students can test the software on a laptop, and what the team must verify before driving the real robot.

**This repository contains the design and instructions.** The Java code, wiring assignments, measurements and test results belong in a separate robot project.

[How the robot drives](docs/how-the-robot-drives.md) · [Read the robot specification](2027-SystemCore-Foundation-v2.0.md) · [Set up a project](#start-on-windows-with-vs-code) · [Agent instructions](#agent-instructions)

**Working on the chassis?** [How to measure and calibrate](docs/measurement-guide.md) · [Fillable one-page worksheet](docs/drive-worksheet.pdf) · [Markdown worksheet](docs/drive-worksheet.md)

Simulation needs no hardware answers. For a rectangular chassis, start with the distance between steering axes front to back and side to side. If you already have Tuner X constants for this robot, share the file and fill only the gaps. Download the PDF and save a copy before typing. Keep completed sheets in the robot project.

## What we’re building

We’re starting with a practice chassis that has four swerve modules. Each wheel can turn and drive independently, so the robot can move sideways while rotating. With field-relative driving, pushing the stick forward keeps the robot moving in the same direction on the field as it turns.

The first version covers driving, adjustable speed, position tracking and power protection. Students will be able to simulate the drivetrain on a computer and use AdvantageKit to record and replay what happened during a drive.

The goal is to reuse the software and tests on the competition robot. That robot will need its own measurements, calibration and safety checks. Vision, autonomous driving and other mechanisms come later.

Start with the **Foundation** for a working desktop drive. Choose **Practice** when preparing the chassis for commissioning. Choose **Competition preparation** when adapting proven work. The [delivery plan](docs/implementation-workflow.md#choose-a-delivery) lists what to demonstrate before moving on.

## Where to start

| If you want to… | Start here |
|---|---|
| Understand the controls or how the robot handles a fault | [Robot specification v2.0](2027-SystemCore-Foundation-v2.0.md), sections 4–6 |
| Measure the chassis or plan the wiring | [Measurement guide](docs/measurement-guide.md) and [worksheet](docs/drive-worksheet.md) |
| Document the robot for students and pit crew | [Robot README diagrams, debugging and pit guides](docs/coding-guidelines.md#8-leave-the-next-student-a-usable-project) |
| Write or test robot code | [Implementation workflow](docs/implementation-workflow.md) and [coding guidelines](docs/coding-guidelines.md) |
| Check someone’s work | [Independent review checklist](docs/review-checklist.md) |
| Work with a coding agent | [Agent instructions](#agent-instructions) |

## Start on Windows with VS Code

You can start before the chassis is assembled. Leave measurements and wiring blank and use simulated values for desktop tests.

Install [Git for Windows](https://git-scm.com/download/win) and use the team's WPILib installation of VS Code for robot development. For the setup below you only need Git and Windows PowerShell 5.1 or PowerShell 7.

### 1. Open the robot folder

In VS Code, choose **File → Open Folder**. Open the folder containing the robot's `gradlew.bat`, or create an empty folder for a new robot project. Keep BIOCORESpec in a separate folder alongside it.

```text
C:\FRC\
    BIOCORESpec\     ← the design
    PracticeRobot\   ← open this folder in VS Code
```

Choose **Terminal → New Terminal**. If the prompt doesn't start with `PS`, use the dropdown next to **+** to open **PowerShell**. Check the folder and tools.

```powershell
Get-Location
git --version
```

If `docs\biocore` already exists in the robot project, skip the copy and go to **Verify the copy**. Keep the team's existing revision.

### 2. Copy the reviewed design once

<details>
<summary>Show the PowerShell setup commands for a new project</summary>

If you don't already have the neighboring BIOCORESpec folder, run this from the **robot folder**.

```powershell
git clone https://github.com/longjw01/BIOCORESpec.git ../BIOCORESpec
```

Check which commit you are about to copy. Use the commit reviewed by the team. If the team gave you a specific commit ID, replace `HEAD` below with that ID. Stop if Git reports an error or the commit is wrong.

```powershell
$revision = git -C ../BIOCORESpec rev-parse --verify 'HEAD^{commit}'
if ($LASTEXITCODE -eq 0) { git -C ../BIOCORESpec log -1 --oneline $revision }
```

Once the commit matches, paste this whole block into the **same PowerShell terminal**. It copies the tracked design files without installing BIOCORESpec's own agent instructions or overwriting an existing bundle.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    if (-not $revision -or $revision -notmatch '^[0-9a-f]{40}$') { throw 'Check the source commit first.' }
    $dest = 'docs\biocore'
    if (Test-Path -LiteralPath $dest) { throw 'Bundle already exists. Verify it below.' }
    $archive = Join-Path ([System.IO.Path]::GetTempPath()) "biocore-$(New-Guid).zip"
    try {
        git -C ../BIOCORESpec archive --format=zip "--output=$archive" $revision README.md 2027-SystemCore-Foundation-v2.0.md docs
        if ($LASTEXITCODE -ne 0) { throw 'Could not read the design from that commit.' }
        New-Item -ItemType Directory -Path $dest | Out-Null
        Expand-Archive -LiteralPath $archive -DestinationPath $dest
        Set-Content -LiteralPath "$dest\REVISION" -Value $revision -Encoding ascii
    } finally {
        if (Test-Path -LiteralPath $archive) { Remove-Item -LiteralPath $archive }
    }
}
```

</details>

### Verify the copy

```powershell
Get-Content .\docs\biocore\REVISION
Get-ChildItem .\docs\biocore
Test-Path .\docs\biocore\docs\agent-prompts.md
```

Look for the full team commit ID, `README.md`, the selected spec, the `docs` folder and a final `True`. If anything is missing, restore the bundle from the recorded commit before continuing. For a deliberate upgrade, use prompt 4. Keep the bundle in the robot project's version control.

### 3. Start development

Using a coding agent? Go to [Agent instructions](#agent-instructions). Otherwise, begin with [M0 in the implementation workflow](docs/implementation-workflow.md#m0--understand-the-requirements-and-check-compatibility).

**Starting from an empty folder?** In WPILib VS Code, press **Ctrl+Shift+P** and choose **WPILib: Create a new project**. Select the Java command-based template for team **4564**. Use a separate folder for the M0 compatibility test so the wizard leaves your robot project untouched. At M1, keep `docs\biocore` beside the generated project files in the folder containing `gradlew.bat` and `build.gradle`.

Once the Java project exists, open its root in VS Code. In PowerShell, run each command separately and stop at the first error.

```powershell
.\gradlew.bat --version
.\gradlew.bat clean build
.\gradlew.bat test
```

Check the test report under `build\reports\tests\test\`. To try the simulation once it is configured, press **Ctrl+Shift+P** and choose **WPILib: Simulate Robot Code**. If the WPILib commands are missing, check that the WPILib extension is enabled in this VS Code window.

**Before moving hardware**, follow section 7 of the [specification](2027-SystemCore-Foundation-v2.0.md). A successful build or simulation does not authorize driving. The team must test stopping and recovery on a secured chassis before floor tests.

## Agent instructions

### Starting an agent session

Complete [setup steps 1 and 2](#start-on-windows-with-vs-code) first. Open the agent in the **robot project**. For Practice, add “Target Practice” to prompt 1 or 2. For competition preparation use prompt 10. Use the table to choose a task, then paste the matching prompt from the project’s copy of `docs/biocore/docs/agent-prompts.md` into the session.

| Goal | Prompt |
|---|---|
| Build the Foundation or prepare for Practice | [1 · Build one delivery](docs/agent-prompts.md#1-build-one-delivery) |
| Pick up existing work | [2 · Continue implementation](docs/agent-prompts.md#2-continue-implementation) |
| Stop after a first desktop demonstration | [3 · Desktop demonstration](docs/agent-prompts.md#3-first-desktop-demonstration) |
| Adopt an updated specification | [4 · Apply a specification change](docs/agent-prompts.md#4-apply-a-specification-change) |
| Review, troubleshoot or prepare for competition | [Tasks 5–10](docs/agent-prompts.md) |

### Instructions for the coding agent

1. Give students Windows PowerShell commands for the VS Code terminal. Use `.\gradlew.bat` for Gradle. Check `docs/biocore/REVISION`. Read the bundled specification, coding guidelines, workflow and review checklist. Preserve existing work and flag conflicts.
2. Follow the selected task. For Foundation ask no hardware questions. For Practice follow CFG-04 and read the supplied constants and worksheet before asking about gaps. Keep unknown hardware values unset and continue independent desktop work.
3. Test each behavior and arrange independent reviews at the required milestones. Report what passed, what remains unverified and what needs a person or the physical robot.
4. Keep this work on the desktop. Do not deploy, operate hardware or issue motion approvals.
5. Keep the copied documents under version control and exclude them from automatic formatting. When setting up a new project, add a link to this section in the robot project’s own `AGENTS.md` without replacing existing instructions. BIOCORESpec’s root `AGENTS.md` is for maintaining this documentation repository only.
