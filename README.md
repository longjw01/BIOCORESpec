# BIOCORESpec

BIOCORESpec is Team 4564’s plan for building and testing the Java software that will drive our SystemCore robot in the FIRST Robotics Competition (FRC). It describes how the robot should respond to the driver, how students can test the software on a laptop, and what the team must verify before driving the real robot.

**This repository contains the design and instructions.** The Java code, wiring assignments, measurements and test results belong in a separate robot project.

[How the robot drives](docs/how-the-robot-drives.md) · [Read the robot specification](2027-SystemCore-Foundation-v2.2.md) · [Windows setup](#start-on-windows-with-vs-code) · [First drive](#first-successful-drive) · [Agent instructions](#agent-instructions)

**Working on the chassis?** [How to measure and calibrate](docs/measurement-guide.md) · [Fillable one-page worksheet](docs/drive-worksheet.pdf) · [Markdown worksheet](docs/drive-worksheet.md)

Simulation needs no hardware answers. For a rectangular chassis, start with the distance between steering axes front to back and side to side. If you already have Tuner X constants for this robot, share the file and fill only the gaps. Download the PDF and save a copy before typing. Keep completed sheets in the robot project.

## What we’re building

We’re starting with a practice chassis that has four swerve modules. Each wheel can turn and drive independently, so the robot can move sideways while rotating. With field-relative driving, pushing the stick forward keeps the robot moving in the same direction on the field as it turns.

The first version covers driving, adjustable speed, position tracking and power protection. Students start with a [2D Drive view and visual example](2027-SystemCore-Foundation-v2.2.md#the-2d-drive-view). The marker moves at M2, the four tires steer at M3 and fault and power information appears at M4. The Practice milestone adds [live 3D driving in AdvantageScope](#drive-in-3d-at-m5) and AdvantageKit replay.

The goal is to reuse the software and tests on the competition robot. That robot will need its own measurements, calibration and safety checks. Vision, autonomous driving and other mechanisms come later.

Start with the **Foundation** for a working desktop drive. Choose **Practice** when preparing the chassis for commissioning. Choose **Competition preparation** when adapting proven work. The [delivery plan](docs/implementation-workflow.md#choose-a-delivery) lists what to demonstrate before moving on.

## Where to start

| If you want to… | Start here |
|---|---|
| Understand the controls or how the robot handles a fault | [Robot specification v2.2](2027-SystemCore-Foundation-v2.2.md), sections 4–6 |
| Measure the chassis or plan the wiring | [Measurement guide](docs/measurement-guide.md) and [worksheet](docs/drive-worksheet.md) |
| Document the robot for students and pit crew | [Robot README diagrams, debugging and pit guides](docs/coding-guidelines.md#8-leave-the-next-student-a-usable-project) |
| Write or test robot code | [Implementation workflow](docs/implementation-workflow.md) and [coding guidelines](docs/coding-guidelines.md) |
| Check someone’s work | [Independent review checklist](docs/review-checklist.md) |
| Work with a coding agent | [Agent instructions](#agent-instructions) |

## Start on Windows with VS Code

For a new project, install the tools, create and build the Java project, then copy the design. **Already have a robot project?** Open its root, verify the existing build before changing pins and go to [Check the project](#check-the-project). If it already contains the design, [verify the copy](#verify-the-copy). For an alpha project, follow the [M0 migration steps](docs/implementation-workflow.md#m0--understand-the-requirements-and-check-compatibility) before targeting hardware.

### What to install

**Beta 1 development stack · checked December 28, 2026.** The [SystemCore compatibility matrix](https://github.com/wpilibsuite/SystemcoreTesting#third-party-library-compatibility-by-wpilib-version) lists both libraries for this WPILib release. A Linux desktop probe passed a clean offline build and 11 tests, including Phoenix simulation and compressed and uncompressed AdvantageKit log round trips. Still run M0 on the team laptop. Hardware checks come later.

| Tool | Version and instructions |
|---|---|
| [Git for Windows](https://git-scm.com/download/win) | Install the current Windows release. Use Windows PowerShell 5.1 or PowerShell 7. |
| [WPILib installer](https://github.com/wpilibsuite/allwpilib/releases/tag/v2027.1-1.0-beta) | **2027.1-1.0-beta** on 64-bit Windows 11. Choose the matching Windows download in the release notes, mount the ISO and run the installer. Include the supplied VS Code and Java tools. Open that WPILib VS Code. |
| Java and Gradle | JDK **25**, GradleRIO **2027.1-1.0-beta**, Gradle **9.4.1** via the project wrapper. No global Gradle install. |
| [Phoenix 6](https://raw.githubusercontent.com/wpilibsuite/vendor-json-repo/main/2027.1-1/Phoenix6-frc2027.1-1-beta-1.json) and [AdvantageKit](https://github.com/Mechanical-Advantage/AdvantageKit/releases/download/v27.0.0-beta-1/AdvantageKit.json) | **27.0.0-beta-1** for both. Select regular Phoenix 6, without Phoenix Replay. Add these to the robot project after the starter build. |
| [AdvantageScope](https://github.com/Mechanical-Advantage/AdvantageScope/releases/tag/v27.0.0-beta-2) | **27.0.0-beta-2** for logs and [3D driving at M5](#drive-in-3d-at-m5). Check compatibility at M0. The first drive uses the simulation window. |
| [Phoenix Tuner X Preview](https://github.com/wpilibsuite/SystemcoreTesting/blob/main/CTR-Phoenix.md) | Hardware only. Use Preview **2027.0.X** with Phoenix device firmware **27.0.X**. |

**Before connecting a robot**, match SystemCore OS **2027.1.x** to the actual board revision. [Image 2027.1.0-beta-release-271](https://github.com/LimelightVision/systemcore-os-public/releases/tag/limelightosr-2027.1.0-beta-release-271) is for Beta boards. Use [FIRST Driver Station 2027.1.0-beta](https://github.com/wpilibsuite/FirstDriverStation-Public/releases/tag/v2027.1.0-beta). NI Driver Station is incompatible. Skip imaging and Driver Station setup for desktop SIM.

### 1. Create the Java project

1. In VS Code open **Terminal → New Terminal** and select **PowerShell**. From a parent folder such as `C:\FRC`, run the commands below. Skip cloning if the team already supplied BIOCORESpec here.

   ```powershell
   git --version
   git clone https://github.com/longjw01/BIOCORESpec.git
   ```

2. Press **Ctrl+Shift+P** → **WPILib: Create a new project**. Choose the Java **Commands v2** template for SystemCore, team **4564**, project name **PracticeRobot**. Choose the parent folder and have the wizard create the project folder once.
3. Use **File → Open Folder** on `C:\FRC\PracticeRobot`. Open a fresh PowerShell terminal there. Keep `BIOCORESpec` and `PracticeRobot` side by side.

### Check the project

Keep the Commands v2 layout recognizable as you add features. Start with the [team package conventions and examples](docs/coding-guidelines.md#organize-a-command-based-project). At M1 review the actual layout. At M3 test independent commands alongside driving. The future elevator and arm example requires no extra hardware or production code for Foundation.

Run each command separately. Stop on an error and use [Java and Gradle troubleshooting](docs/implementation-workflow.md#if-gradle-or-java-fails-before-compilation).

```powershell
Get-Location
Get-Item .\gradlew.bat, .\build.gradle
Get-Content .\.wpilib\wpilib_preferences.json
.\gradlew.bat --version
.\gradlew.bat clean build
```

Confirm the project root, team 4564 and **BUILD SUCCESSFUL**. Check the launcher and daemon JVMs against Java 25 for new projects or the verified pins for an existing project. An empty starter can report `test NO-SOURCE`. That means no tests ran. If a tool is missing, check the WPILib installation and reopen its VS Code.

**New project only.** Use the WPILib vendor dependency manager in VS Code to install the two listed libraries from the catalog or linked JSON files. Keep Commands v2. Check that all three manifests in `vendordeps` have `wpilibVersion` matching the project’s `projectVersion` (`2027.1-1`), then rerun `.\gradlew.bat clean build`. The agent or programmer completes the [AdvantageKit setup at M0](docs/implementation-workflow.md#m0--understand-the-requirements-and-check-compatibility). A successful build alone won't make a robot move.

### 2. Copy the reviewed design once

<details>
<summary>Show the PowerShell commands for the first copy</summary>

Run these commands in the robot project root. If an existing robot project has no neighboring `..\BIOCORESpec` folder, first run `git clone https://github.com/longjw01/BIOCORESpec.git ../BIOCORESpec` here.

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
    foreach ($file in 'gradlew.bat', 'build.gradle', '.wpilib\wpilib_preferences.json') {
        if (-not (Test-Path -LiteralPath $file -PathType Leaf)) { throw "Open the robot project root first. Missing $file" }
    }
    $dest = 'docs\biocore'
    if (Test-Path -LiteralPath $dest) { throw 'Bundle already exists. Verify it below.' }
    $archive = Join-Path ([System.IO.Path]::GetTempPath()) "biocore-$(New-Guid).zip"
    try {
        git -C ../BIOCORESpec archive --format=zip "--output=$archive" $revision README.md 2027-SystemCore-Foundation-v2.2.md docs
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

### 3. Build the first drive

In the **robot project**, use [agent prompt 3](docs/agent-prompts.md#3-first-desktop-demonstration) for the shortest demonstration or follow [M0 through M2](docs/implementation-workflow.md#m0--understand-the-requirements-and-check-compatibility) yourself. Prompt 1 continues through the Foundation. The Java starter and the copied design do not yet contain drive code.

### First successful drive

**After M2 is implemented**, try this desktop exercise with no robot connected. The [example window](2027-SystemCore-Foundation-v2.2.md#the-2d-drive-view) shows later features too. At M2 focus on the grid, robot marker, request, speed and status.

1. In the robot folder run `.\gradlew.bat test` and inspect the results under `build\reports\tests\test`. Confirm tests actually ran.
2. Press **Ctrl+Shift+P → WPILib: Simulate Robot Code**. Choose **Sim GUI**, leave **Use Real DriverStation** off and check the program says **SIM**.
3. In the simulator map an Xbox controller to joystick port **0**, or use the keyboard mapping in the robot project's README. Open the **Drive** view named there. Look for the robot marker, speed and the reason motion is blocked.
4. With controls released, select **Teleop** and enable simulated control. Wait for **Ready**. Push gently forward, release, then try reverse. Hold each direction long enough for the grid to scroll while the robot stays visible. The marker should move in opposite directions and slow to a stop on release.
5. Disable while driving. The drive request must go neutral immediately. Re-enable with the stick held. It must stay blocked until you center, wait for **Ready** and give a new command. Disable and stop the simulation when done.

**No movement?** Check SIM mode, port 0, enable state and the displayed reason. A missing Drive view means the M2 visualization or its launch settings need checking. [Turning and other controls](docs/how-the-robot-drives.md) come later.

### Drive in 3D at M5

**Practice milestone, desktop only.** The Foundation drive uses the [2D Drive view](2027-SystemCore-Foundation-v2.2.md#the-2d-drive-view) with a simple motion model. Keep that view open for this exercise. At M5 Phoenix simulates the drivetrain. AdvantageScope displays the result live or from an AdvantageKit log.

1. In WPILib VS Code repeat [first drive](#first-successful-drive) steps 1–3. Leave SIM disabled while setting up the display.
2. In AdvantageScope choose [File → Connect to Simulator](https://docs.advantagescope.org/overview/live-sources/) and select NetworkTables. Open a [3D Field](https://docs.advantagescope.org/tab-reference/3d-field/) tab. Use a fixed field camera and the field origin listed in the robot README.
3. Drag the estimated pose onto the field as **Robot** and simulated truth as **Ghost**. Choose the same built-in model for both. Add the measured module vectors to a [Swerve tab](https://docs.advantagescope.org/tab-reference/swerve/). If data is missing, check the SIM connection and the logged field names in the robot README.
4. Enable simulated Teleop with centered controls. Wait for **Ready**, drive forward briefly and stop. Turn a quarter turn with the right stick and stop. Push the left stick forward again. The robot should travel in the original field direction. Center the sticks and let the wheels stop. Hold D-pad up. It should now drive toward its nose. Release and wait for **Ready**.
5. Close AdvantageScope while SIM stays running. Use the Drive view to repeat the first drive’s forward, stop, disable and rearm checks. Control should behave the same.
6. Disable, stop SIM and open the saved log in AdvantageScope. Scrub back through the turn. The robot and ghost should nearly overlap on an ideal run. Open the separate wheel-radius test log to see the estimate pull ahead.

**Before moving hardware**, follow section 7 of the [specification](2027-SystemCore-Foundation-v2.2.md). A successful build or simulation does not authorize driving. The team must test stopping and recovery on a secured chassis before floor tests.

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
