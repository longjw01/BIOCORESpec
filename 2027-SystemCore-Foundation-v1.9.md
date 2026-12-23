# Team 4564 • SystemCore drivetrain foundation v1.9

**Adopting v1.9 from v1.8.** Start with [How the robot drives](docs/how-the-robot-drives.md). Use the new CFG-12 stage file and retire all previous permits. Remove the optional CFG-13 trial path (retired). Keep Full locked under DRV-05. Recheck stage evidence. Complete desktop TEST-01 and TEST-03 at stage A. Complete physical checks at the applicable stages in §7 before advancing. DRV-03 and SAFE-07 define D-pad starts and stops. SAFE-03 and SAFE-08 add desktop defaults. OBS-07 narrows replay to drive decisions. DOC-01 and TEST-04 add robot diagrams and guide exercises under [coding guidelines §8](docs/coding-guidelines.md#8-leave-the-next-student-a-usable-project). SYS-05 moves stop feasibility to project setup. SAFE-03 adds timing characterization. DRV-07 and TEST-03 close a precision-release speed increase. TEST-02 adds driver checks. Revalidate these paths and use the [delivery plan](docs/implementation-workflow.md#choose-a-delivery). Preserve prior evidence and record any checks still pending.

**Earlier changes in v1.8 from v1.7.** PWR-02 through PWR-06 add combined-load checks, trip recovery, performance evidence and future mechanism rules. PWR-01 and SAFE-04 distinguish warnings from actual shutdowns. SAFE-08 requires the approved stator value to survive vendor setup. Version 1.8 supersedes v1.7 for projects that adopt it. Retain original calibration and review records. Recheck affected power settings, tests and permissions before adoption on hardware. No blanket reduction in drive performance is authorized.

**First build — development chassis.** Students should be able to take an unwired chassis from a desktop simulation to a measured drive test, diagnose an unexpected move from a log, then reuse the software on another chassis. This is a design specification. No physical tests are claimed.

**How to start.** Begin with the CFG-04 interview and stage A in §7. Leave unknown hardware values empty in §3. Resolve the stack in §2 before deployment. Sections 4–6 define what the same drive program must do on the robot, in simulation and in replay. No real chassis has been signed off by this document.

## 1. Reuse contract

**CFG-01** Keep three separate records. Shared software defines controls, units, failure behavior, logging and tests. A versioned hardware profile describes one physical robot. A commissioning record pairs that profile revision with a build and evidence. Use DEV for this chassis, SIM for synthetic fixtures and COMP for the eventual competition robot. Only create COMP when its hardware is known.

**CFG-02** Select a single real profile at build time. Display and log profile, revision and target controller identity. Check against the installed controller identifier where available, otherwise require an explicit predeploy identity check. Never auto-select DEV on an unknown controller. Simulation and replay must never open real actuator IO. Empty cells mean unknown. Zero can be a valid CAN ID or offset. Do not substitute a simulation value for missing hardware.

**CFG-03** Copy the worksheet structure into version control once per chassis. Generate code or load validated immutable configuration from one source. Incomplete records must still build and report missing fields. Validate before constructing the CTRE drivetrain. A bad record must leave diagnostics reachable without actuating or configuring guessed devices.

### Required configuration interview for the coding agent

**CFG-04 • Start here.** At project creation and before each commissioning stage, read the active chassis profile, §3 worksheets, wiring record and previous answers. Compare each cell against the available evidence. Ask the team only for unresolved, changed or conflicting items. Use the following prompts in small groups as the relevant work becomes possible. Include current values, units, affected corners or devices and why the answer matters. Accept partial answers and **Unknown / Not yet available** for every question. Record the next measurement or test and defer asking again until that milestone or a reported change. Never pause unrelated work to wait for a physical measurement.

| When | Ask the team | What depends on it |
|---|---|---|
| Project setup | Which chassis serial, profile revision, SystemCore serial and image are installed? Which radio and network layout are in use? | Deployment identity and communications |
| Mechanical build | Which module model, ratio option and tread were installed? Is the chassis symmetric? What are wheelbase and track width between steering axes, or the signed X/Y of each corner? Include units. | Confirm gearing and establish one valid geometry for integrated drive. Derive symmetric coordinates under HW-02 and show them for review. |
| Electrical inspection | For each populated bus, what are the actual interface, mode, termination and device order? What are the IDs for the PDH, Pigeon and each corner’s drive, steer and encoder? | CAN 1 identities and topology for drive. CAN 0 ID for PDH telemetry. Flag mismatches with CAN-01. |
| Electrical inspection | For each device in HW-03, including SystemCore and radio, what supply or PDH channel, breaker, wire gauge, firmware and applicable license are installed? | Verify wiring protection before power and device compatibility before use. Missing channel labels alone affect diagnostics. |
| Calibration | Which Pigeon model and mounting yaw, pitch and roll in degrees? For each corner, what are its absolute offset in turns, encoder direction and drive and steer inversions? | Heading and module control. Use stages B–C to collect values before integrated drive. |
| Characterization | What are the frame and bumper lengths and widths, loaded wheel radius, operating mass and yaw inertia? Include units, measurement method and build condition. | Envelope, characterization and future planning. Use confirmed nominal wheel radius for initial checkout. |

**CFG-05 • Record answers once.** The coding agent maintains one versioned file per chassis, such as `config/DEV.json`. For each field store value, unit, status, source and revision. Represent missing values as null, preserve explicit zero and false, and record a reason for any inapplicable cell. Never infer wiring from device order, copy measurements from another robot or promote SIM data. Convert supplied units explicitly. On contradictory answers retain the last confirmed record, flag the affected field for review and ask which source is correct. Invalidate only dependent checks when hardware changes. A supplied value is distinct from a physical test result.

**CFG-06 • Living status report.** Generate `docs/<profile>-configuration-status.md` from the active profile after every update and before deployment. Use the following starter rows and expand every §3 field, including separate rows per corner, device and quantity. Include source, revision and next action. Keep measurements blank until available. “Confirmed design” records a team choice. “Verified” requires evidence on this chassis.

| Parameter | Value | Status | Required for | Next action |
|---|---|---|---|---|
| Drive ratio | 6.026785714285714 | Confirmed design | Drive | Check installed gearing |
| Drivetrain bus | CAN 1 | Confirmed design | Drive | Verify 13 devices |
| REV PDH bus | CAN 0 | Confirmed design | Power telemetry | Verify PDH identity |
| Wheelbase | | Awaiting measurement | Symmetric geometry | Measure between steering axes |
| FL drive ID | | Awaiting wiring | Drive | Confirm in discovery |
| FL encoder offset | | Awaiting calibration | Drive | Measure at stage C |
| Operating mass | | Awaiting measurement | Characterization | Weigh with battery |
| FL drive PDH channel | | Awaiting wiring | Diagnostics | Trace supply |

**CFG-07 • Predeployment checklist.** State the target profile, build, intended stage and highest stage supported by evidence. List each open item once under deployment blockers, powered checkout blockers, integrated drive blockers, or deferred diagnostics and characterization. Give the reason, next action and responsible discipline. Explicitly state whether desktop work, disabled discovery and integrated motion can proceed independently. Apply SAFE-01 and the stage criteria in §7. The interview never authorizes powered operation. Keep discovery available with incomplete drive settings. Report when no open items remain.

**Acceptance test.** Start with the blank DEV worksheet. Provide partial answers, a valid zero offset, a false inversion and an unknown CAN ID. Reopen the project and verify exact persistence, no repeat prompts for resolved fields, successful SIM operation and a named drive blocker. Resolve the ID, then leave a PDH channel label blank. Verify only a diagnostics warning for that label. Change a module and confirm its calibration requires fresh evidence while unrelated records survive. Verify COMP inherits no DEV measurements or approvals.

**CFG-08 • Development workflow.** The agent conducts the interview in the development environment. No AI, interview service, configuration server or database runs on the robot. Read available manifests, device exports and prior evidence before asking. Also confirm physical front, labeled corners, encoder magnets, hardware revision, battery ID, controller mapping and permitted stage. Never write assignments during discovery.

**CFG-09 • Deployment.** Use config/DEV.json or config/COMP.json validated against a versioned schema. Include a generated immutable copy of exactly the selected real profile as a Java application resource. Embed the expected profile, revision and content digest in build metadata. Generate reports per profile. Inspect the packaged resource and start from an empty working directory in CI. Compare the disabled target’s reported identity and digest with the build. Missing, malformed, wrong-target or mismatched data leaves diagnostics and external discovery available with no real drive construction. An incomplete but valid file supports diagnostic builds. SIM fixtures stay in desktop resources.

**CFG-10 • Evidence.** Use UNKNOWN, PROPOSED, ASSIGNED, MEASURED, VERIFIED, CONFLICT, INVALIDATED or NOT_APPLICABLE. Starter table text describes progress. Confirmed design maps to ASSIGNED. Keep last confirmed data for audit only during conflict. CONFLICT and INVALIDATED block dependent use. Never accept N/A for required geometry or drive identity. Stage B verifies device identities and protection, C verifies signs, orientation and offsets, D verifies integrated performance. Do not require D evidence to enter D. Validated derived geometry counts when the source measurements and front are verified.

| Replacement | Reopen checks before dependent use |
|---|---|
| Encoder or magnet | Identity, alignment, offset and direction |
| Motor or whole module | Affected identity, inversion, gains and response. Whole module also requires all corner calibration. |
| Wheel or tread | Recheck radius and distance at checkout speed before restoring higher profiles |
| Pigeon | Mount, signs, reference and heading recovery |
| Frame or wiring | Affected geometry, topology, protection and performance |
| PDH | Supply inspection and channel telemetry |
| Controller, image or firmware | Affected compatibility, identity, configuration and functional tests |

Revoke affected speed approvals when dependencies change. Preserve unrelated evidence. Record reviewer, revision and date before reinstating a permission.

**CFG-11 • Independent identity.** Before constructing devices compare profile identity with an independently read controller identifier or a recorded operator comparison to the physical label if unavailable. A digest bundled with a profile checks consistency only. Forbid static initialization that opens devices before validation. Reject stale reports by revision. Generate each profile’s report separately. Require a reason for N/A, including non-CAN equipment. Reopen checks for modified steering magnets and material changes to battery supply or load.

**CFG-12 • Motion permission.** Package one reviewed stage file. The robot checks chassis and controller identity, CFG-09 profile revision and digest, control revision, stage, allowed speed profiles and finite positive translation, rotation and wheel caps in declared units. Compare against independent identity, build metadata and stage ceilings at startup. Missing, conflicting, revoked, outdated or excessive permission allows diagnostics only. Keep validated limits read-only and enforce the lowest applicable caps at final dispatch without file access. No operator override.

Keep reviewer, date, actual build ID, stack and evidence in the commissioning record. Before deployment compare the diff with the last reviewed build. Reuse an unchanged stage file for verified presentation-only changes such as a label. Record the new build and check the display and timing. For controls, safety, hardware settings, runtime, dependencies or uncertain impact, change the control revision in build metadata, reject stale approval and review affected tests before reissuing. An axis sign change requires direction and stop checks under restricted authority before restoring floor approval. Apply CFG-10 to replacements even with unchanged code. Test both a label-only rebuild and a changed control revision with the old file. Software cannot classify an unreported change. The team verifies that classification before use.

| Evidence already accepted | Highest new authority available for review |
|---|---|
| None through B | No robot application motion. C is supervised vendor checkout only. |
| A–C plus approved fixture plan and bounds | Fixture only, capped at the lower of approved fixture limits and Checkout |
| C2 passed | D then E at Checkout, subject to floor limits |
| D and E passed | F at reviewed Normal limits |
| F passed | Continued practice up to reviewed Normal limits. Full stays locked. |

After C and successful package and identity validation, allow disabled initialization on the secured fixture for SAFE-08 readback. Require successful readback before any powered C2 action. Repeat startup checks on each boot.

Use the most restrictive applicable translational, angular and wheel limits. Display fixture-only status prominently. A person must verify restraint before each fixture enable. The application cannot detect stands, unreported replacements or offline revocation. Keep the robot disabled during changes, withdraw superseded packages and verify the installed build and physical inventory against the current record before use or rollback. Never rely on an old archived permit alone.

## 2. Platform and compatibility

**SYS-01** Start from a matching SystemCore WPILib Java command-based template. Target Java 25 subject to the selected release. Use Phoenix 6 native swerve, WPILib commands, AdvantageKit, AdvantageScope and a compatible Elastic driver view. Use WPILib REV PDH access where supported. Require REVLib only for an actual dependency. No camera, mechanism, path library or operator controller is required.

**SYS-02** Before committing to a hardware stack, document the compatible SystemCore image, FIRST Driver Station, JDK, WPILib, GradleRIO, Phoenix, device firmware, AdvantageKit processor/runtime and viewing tools. Pin the tested set with the build. Use a minimal probe to verify clean build, simulation, replay and a disabled target boot before enabling real outputs. If a matching combination is unavailable, identify the blocked feature and continue independent desktop work. Never combine incompatible alpha and beta packages.

The [2027 beta release](https://github.com/wpilibsuite/allwpilib/releases/tag/v2027.1-1.0-beta) changes field axes, lifecycle APIs and Driver Station compatibility. Check the [compatibility matrix](https://github.com/wpilibsuite/SystemcoreTesting), [Phoenix notes](https://github.com/wpilibsuite/SystemcoreTesting/blob/main/CTR-Phoenix.md) and [AdvantageKit migration guide](https://github.com/Mechanical-Advantage/AdvantageKit/blob/main/docs/docs/whats-new/migration-guide.md) at selection time. Recheck CAN naming, power logging, timestamp units and dashboard compatibility on upgrades.

### Release checkpoint • SYS-03

Release checkpoint for WPILib Beta 1. WPILib, SystemCore OS, AdvantageKit and the SystemCore compatibility matrix rechecked 2026-12-22. Recheck before selecting a build. Versions in separate rows do not establish joint compatibility.

| Source | Latest observed relevant release | Consequence |
|---|---|---|
| [WPILib](https://github.com/wpilibsuite/allwpilib/releases/tag/v2027.1-1.0-beta) | 2027.1-1.0-beta | Requires matching 2027.1.0-beta image and FIRST DS. Alpha 8 vendordeps incompatible. |
| [SystemCore OS](https://github.com/LimelightVision/systemcore-os-public/releases) | 2027.1.0-beta-release-271 and alpha-441 builds | Match the physical board revision and software family. |
| [Phoenix SystemCore](https://github.com/wpilibsuite/SystemcoreTesting/blob/main/CTR-Phoenix.md) | 26.70.0-alpha-2 | Vendor notes identify WPILib alpha 7. Verify separate device firmware matrix. |
| [AdvantageKit](https://github.com/Mechanical-Advantage/AdvantageKit/releases) | 27.0.0-alpha-7 | Verify runtime and processor together. |
| [AdvantageScope](https://github.com/Mechanical-Advantage/AdvantageScope/releases) and [Elastic](https://github.com/Gold872/elastic-dashboard/releases) | 27.0.0-beta-1 and 2027.0.0-beta1 respectively | Validate actual log and live widget compatibility separately. |

At the Beta 1 review the matrix lacked matching Phoenix 6, AdvantageKit and REVLib releases. Hold that combination until SYS-05 is satisfied. This snapshot does not pin future builds. A candidate for supported test hardware is WPILib alpha 7 with matching alpha DS, image revision 14–18 subject to board and vendor restrictions, and the alpha libraries above. Never downgrade a production controller on this basis. For any stack verify the selected release’s field frame, lifecycle, timestamps and port APIs. No assumed beta axes on alpha.

**SYS-04** Record source URLs, exact versions and evidence for dependency resolution, clean build, packaged profile, desktop launch, replay, disabled target boot, native CAN discovery and retrieved log. Keep unsupported combinations out of deployment. Run a minimal disabled target probe before integrated hardware work. Missing target access leaves hardware steps pending without blocking desktop development.

**SYS-05 • Select at project creation and on upgrades.** Compare official release notes, [vendor manifests](https://github.com/wpilibsuite/vendor-json-repo), downloadable Java and native artifacts, firmware matrices and current controller revision. Prefer the newest mutually supported stable set, then a supported beta, then a supported DEV-only alpha. A release family label alone is insufficient. Record rejected combinations and reasons. Refresh an outdated snapshot when verified evidence changes. Require Phoenix and AdvantageKit, add REVLib only if a required feature needs it. Validate native CAN 1 access, PDH on CAN 0, annotation processing, log round trip, desktop JNI and deployable packaging in a minimal probe. Cache the pinned dependencies and repeat the clean build offline. Record target-only evidence separately. Never auto-upgrade equipment.

**Stop feasibility at M0 (SAFE-05).** In the Phoenix source linked under SAFE-07, `SwerveDrivetrain.setControl` installs a request and `NativeSwerveRequest.applyNative` documents execution at the odometry rate. A stopped Java loop may leave native updates running. This observation establishes no firmware timeout. Check the selected versions before committing to a production design.

Trace each drive and steering path from the last fresh application command to the device. Record which component expires motion, its time base and bound, whether repeats renew it and what prevents restart. Cover a paused Java loop with Driver Station traffic, loss of that traffic, bus isolation and restoration. Cite vendor evidence or mark the path unresolved. Reject a design relying solely on a timer in the stalled loop. If unresolved, continue desktop work and approved secured investigation only. Record the alternative to test before relying on the design. Never claim floor readiness until TEST-02 verifies the installed path.

## 3. Per-chassis worksheet — DEV

**HW-01** Four new swerve modules. Four Kraken X60 drive motors with integrated Talon FX, four Kraken X44 steering motors with integrated Talon FX, four CTRE CANcoders, new Pigeon, REV PDH and planned Phoenix Pro licenses. [SDS MK5n](https://www.swervedrivespecialties.com/products/mk5n-swerve-module) is the reference module. The team confirmed the motor and encoder choices. Verify installed gearing and device identity during discovery.

| Identity | Installed value |
|---|---|
| Chassis serial / profile revision | |
| SystemCore serial / image | |
| Module model / installed ratio option | |
| Wheel tread | |
| Pigeon model / mounting yaw, pitch, roll (deg) | |
| Radio / network topology | |
| CAN interface names, type, termination and device order | |
| Native SystemCore drivetrain CAN port | CAN 1 |
| Native SystemCore REV PDH CAN port | CAN 0 |

| Measurement | Value | Measurement method |
|---|---|---|
| Frame length / width (m) | | Outside frame |
| Bumper length / width (m) | | Installed envelope |
| Wheelbase (m) | | Front to rear steering axes |
| Track width (m) | | Left to right steering axes |
| Loaded wheel radius (m) | | Travel divided by wheel radians |
| Operating mass (kg) | | Weigh with battery |
| Yaw inertia (kg m²) | | Document estimate or test |

**HW-02** Record signed steering-axis positions relative to the drivetrain center. For symmetric geometry derive X and Y from half wheelbase and track, otherwise measure every corner. Use one authoritative geometry. Reject nonfinite, duplicated or inconsistent positions. Identify forward on the chassis before alignment.

| Corner | X m | Y m | CANcoder offset turns | Drive inverted | Steer inverted | Encoder direction |
|---|---|---|---|---|---|---|
| FL (+,+) | | | | | | |
| FR (+,−) | | | | | | |
| BL (−,+) | | | | | | |
| BR (−,−) | | | | | | |

### Native SystemCore CAN allocation

**CAN-01** These are team assignments for DEV and the default COMP design. Centralize the role-to-port mapping in the hardware profile. Use the selected release’s native port API. The worksheet records planned wiring, with installation verification in stage B.

| Port | Role | DEV inventory | Network mode |
|---|---|---|---|
| CAN 0 (can_s0) | Power and general devices | REV PDH only | Classic CAN |
| CAN 1 (can_s1) | Dedicated drivetrain | 4 X60, 4 X44, 4 CANcoders, 1 Pigeon | CAN FD after compatibility verification |
| CAN 2 (can_s2) | Primary mechanisms | Reserved | Unassigned |
| CAN 3 (can_s3) | Secondary mechanisms | Reserved | Unassigned |
| CAN 4 (can_s4) | Expansion | Reserved | Unassigned |

**CAN-02** Prefer globally unique IDs for serviceability. Validate actual conflicts per bus. Never automatically remap a missing device. Reserved buses have no required devices, periodic polling or missing-device warnings. Before activating a reserved bus, document device inventory, compatible mode, wiring order, termination and bandwidth budget. Keep future mechanisms off CAN 1.

**CAN-03** Record availability, utilization, errors and bus-off events per populated network in AdvantageKit where supported. Display trends by bus in AdvantageScope and identify affected devices in driver alerts. Mark unsupported measurements unavailable. Isolate fault response by dependency. Loss of PDH communications alone degrades diagnostics. Loss of required drivetrain feedback inhibits driving under SAFE-01. A future mechanism bus fault stops dependent operations while preserving healthy manual drive.

**HW-03** Enter actual connections. Mark nonapplicable cells explicitly during inspection. Record sensor supply source even for shared circuits.

| Device | Bus | ID | PDH channel or supply | Breaker A | Wire gauge | Firmware / license |
|---|---|---|---|---|---|---|
| SystemCore | | | | | | |
| Radio | | | | | | |
| PDH | CAN 0 | | | | | |
| Pigeon | CAN 1 | | | | | |
| FL-drive | CAN 1 | | | | | |
| FL-steer | CAN 1 | | | | | |
| FL-encoder | CAN 1 | | | | | |
| FR-drive | CAN 1 | | | | | |
| FR-steer | CAN 1 | | | | | |
| FR-encoder | CAN 1 | | | | | |
| BL-drive | CAN 1 | | | | | |
| BL-steer | CAN 1 | | | | | |
| BL-encoder | CAN 1 | | | | | |
| BR-drive | CAN 1 | | | | | |
| BR-steer | CAN 1 | | | | | |
| BR-encoder | CAN 1 | | | | | |

**HW-04** Check legal addressing for the actual bus, device manufacturer and type. Use native SystemCore CAN exclusively. No CANivore. Place all eight Talon FX controllers, four CANcoders and the Pigeon on one native bus. Configure the REV PDH explicitly on a compatible native port. Derive port selections from the wiring record. Never default to a guessed port or an external adapter. Verify termination, actual bus utilization, errors, device resets, licensing and signal rates under representative traffic. Verify native bus mode, supported synchronization and odometry rates against the installed Phoenix release. Verify selected feedback mode on every module. Use FusedCANcoder with required licenses. Permit a supported alternative only after validating it and displaying the active mode.

### Commissioning record

Ask for the following rows as each stage approaches. Expand by signal, event, corner and speed profile as applicable. Record units, evidence, reviewer and revision. A blank required bound blocks the affected test. Obtain limits from installed documentation, bench measurements and team review before applying them.

| Before | Record | Value | Evidence |
|---|---|---|---|
| B | Board revision, identity method, pinned SYS-05 manifest, port mapping | | |
| C | Per-motor stator and supply limits, sustained setting, delay, enable flags and verification method | | |
| C2 | Controller and per-motor trip vs limiting signals, validity, test and recovery | | |
| D | Evidence of independent stop and no restart after a trip between samples | | |
| D onward | Sag warning V and dwell s, recovery V and dwell s, source age limit s (optional warning) | | |
| D onward | Battery check, minimum voltage margin, current and temperature bounds, duty cycle, performance targets and tolerances | | |
| C | Fixture, cutoff, jog voltage, duration, current limits, abort criteria | | |
| C2 motion | Controller mapping, feedback mode, effective config readback, odometry rate | | |
| Before applicable powered test | Signal periods, maximum ages, clock conversions, loop and packet gaps, request lifetime, gyro jump tolerance, configuration attempts and deadline | | |
| C2 | Stop action per event, output removal and rest deadlines, independent observer method | | |
| C2 onward | Stage, allowed profiles, translation m/s, rotation rad/s, wheel m/s, ramp rates, permit record | | |
| D onward | Site clearance, maximum stopping distance, battery ID, voltage and thermal abort criteria | | |
| F | E results for measured radius, Checkout response, braking, power and traction | | |

### Initial reference constants

| Parameter | Starting value |
|---|---|
| Drive, steer and coupling ratios | 6.026785714285714, 26.09090909090909, 3.857142857142857 |
| Wheel radius nominal / reference speed at 12 V | 0.0508 m / 5.12 m/s |
| Steering voltage gains P, I, D, S, V, A | 100, 0, 0.5, 0.1, 2.49, 0 |
| Drive voltage gains P, I, D, S, V | 0.1, 0, 0, 0, 0.124 |
| Drive stator / supply limits | 50 A / 40 A |
| Steering stator / supply limits | 40 A / 30 A |
| Phoenix slip current reference | 100 A |

**HW-05** Confirm ratio definitions and Phoenix gain units before reuse. Review enabled current limits against wiring and motor ratings. Check actual applied limits after Phoenix configuration. Slip current is a traction reference, never permission to override protection. Measure effective radius, speed and traction on each chassis. Never reuse old absolute offsets.

## 4. Control and student-facing architecture

**SW-01** RobotContainer binds one Xbox controller. A WPILib default command requires Drive. Drive owns every drivetrain write, with a final safety check. Its IO adapter alone touches Phoenix. Supply real, physics simulation and replay IO. Keep power and health observation separate. Use ordinary command requirements for interruption. No parallel scheduler or global actuator arbiter. Document one example tracing a stick movement through to the motor request.

**DRV-01** Use meters, seconds and radians internally. Robot +X forward, +Y left, positive yaw counterclockwise viewed from above. Use FL, FR, BL, BR everywhere. For the cited beta, field origin is center, +X toward blue and +Y left when facing +X. Verify against installed season documentation before using field geometry. Use a single Phoenix estimator on hardware. On other release families use the documented season axes and derive alliance forward geometrically. Before establishing a field reference, label odometry LOCAL. Local field-relative driving requires a usable heading, not a known match pose.

**DRV-02** Driver USB 0 default, configurable. Negate left Y for forward, left X for left and right X for CCW. Apply deadband once. For translation magnitude or absolute rotation m, output zero through 0.10, otherwise (min(m,1) − 0.10)/0.90 with original direction or sign. Set redundant Phoenix request deadbands to zero. Never normalize a zero vector. Clamp normalized translation vectors to unit length.

**DRV-09 • Ramp defaults for validation.** Use elapsed seconds and independent configurable normalized acceleration/deceleration limits of 2.5/5.0 for translation and 1.0/2.0 for rotation. Store the previous normalized demand in the driver frame. Multiply deadbanded stick targets by the DRV-07 scale **before** limiting changes and apply the DRV-07 release guard. Limit the translation vector change along the difference to target by rate × elapsed seconds. For a lower magnitude use deceleration. For equal or higher magnitude use acceleration. For opposite demand (negative dot product), first target zero at the deceleration limit, then accelerate on a subsequent cycle. Apply the same rule to scalar rotation. Never overshoot. Time gaps outside SAFE-03 or invalid time require immediate inhibition and rearm. Safety stops bypass all ramps. Use open-loop voltage for wheel propulsion. Retain closed-loop azimuth control. Treat speed limits as request limits. Verify the voltage-to-speed scaling and actual wheel speed at low demand on stands before floor operation. Reset slew history on stale time gaps rather than applying a catch-up acceleration step. Apply DRV-05 limits after shaping. Convert turns/s to rad/s once. Uniformly scale combined translation and rotation as necessary to keep every wheel within its validated speed limit. Apply desaturation once and test diagonal translation plus full rotation.

**DRV-05 • Adjustable speed.** Use the following driver profiles. Percentages apply to the chassis translation limit. The initial reference is 5.12 m/s. Reduce it if loaded tests establish a lower safe limit.

| Profile | Translation cap | Rotation cap |
|---|---|---|
| Checkout | 0.5 m/s | 0.10 turns/s |
| Normal | 70% (3.584 m/s reference) | 0.75 turns/s |
| Full (reserved, locked) | No selectable cap | No selectable cap |

**Profile transitions.** DEV boots in Checkout and resets to Checkout once on each enabled-to-disabled edge. SIM mirrors DEV with selectable test permissions. COMP boots at Normal only when approved, otherwise Checkout, and retains its approved selection through disable. Never boot in Full. In all cases clamp selection to the signed-off maximum.

Process selection in disabled periodic logic independent of drive commands. Use a separate selector latch independent of teleop arming. Arm it after 250 ms of connected neutral input while disabled using the DRV-04 thresholds. Evaluate the next single bumper edge while all other controls remain neutral. Clear the latch on either press, nonneutral input, disconnect or enable. Consume one fresh right/left edge to step up/down within permissions. Ignore chords, held buttons, invalid input and enabled requests. Require another release before stepping again. Retain selection between disabled cycles. Latch on enable, display effective limits and log rejected attempts. Disconnect clears arming. No dashboard overrides.

CFG-12 sets the maximum. Start with Checkout. After A–E including C2, the team may approve Normal at the lesser of 70% of the chassis translation limit and the reviewed Normal cap. Approach the approved limit gradually with a spotter and measured stopping margin. Profile caps limit requests. Measure actual response separately. Reject Full in every profile and stage file. Higher speeds require a future amendment with an incremental test plan, stopping distance, power evidence, space and rollback. Do not implement a trial mode.

**DRV-06 • Priority.** Safety and mode inhibition outrank rearm, then held X-lock, POV, then sticks. With centered demand, keep computing wheel states through deceleration. At zero ramp output request zero drive with brake and hold the last stable wheel axes (initially measured). Verify hold on hardware since a zero velocity request alone may turn wheels forward. On an armed X press clear ramps and command zero translation and rotation. While waiting hold last stable azimuth. Define stationary throughout this document as all four fresh absolute wheel speeds below 0.05 m/s continuously for 100 ms. On reaching stationary latch Phoenix swerve brake with radial wheel axes until X release or inhibition, even if pushed. X release, including while waiting, requires neutral rearm. Disabled or failed control always requests neutral without active steering. Default passive brake, with supervised disabled pit coast only after verifying safe movement and restoring brake before enable.

**DRV-07 • Precision.** Left trigger at or above 0.5 sets the stick target scale to 0.35 for translation and rotation. Exit at or below 0.4. Leave POV speed unchanged. Slew the scale down at 1.3 per second on engagement and back up at the same rate on release, respecting absolute limits. Initialize at 1.0 and restore 1.0 on inhibition or rearm entry. Require trigger released for rearm.

When releasing precision, check translation magnitude and absolute rotation independently after deadband and before wheel limiting. If stick magnitude decreases while scale rises and the previous shaped output is nonzero, cap that axis’s scaled target magnitude at the previous shaped output magnitude before DRV-09 slew. Preserve the requested direction. Keep this cap rule on equal or decreasing samples even after scale reaches 1 until the stick reaches zero or increases again. Clear the guard on re-engagement, inhibition or rearm. Zero still targets zero. A steady stick throughout release may smoothly return to normal speed. For opposite demand always decelerate to zero first. Clear that axis’s guard at zero output so a held reverse request ramps up on the next valid cycle. Clear guards on X-lock and POV entry. This bounds the shaped demand per axis. Check combined motion separately because wheel desaturation may change.

X-lock and precision are proposed DEV bindings. Confirm controller mapping before powered tests.

**DRV-03 • POV and Y.** The D-pad is called POV in WPILib. From armed stick control with centered sticks, zero ramps and stationary wheels, accept only a fresh change from released to exact up or down. Reject other starts until released. Rejected edges leave sticks active and never queue.

While held, ramp from zero toward robot-relative forward (up) or reverse (down), with no lateral motion or rotation. Use the smaller of 0.5 m/s and the approved translation cap as the speed for normalized demand 1. Apply DRV-09 translation acceleration to this normalized demand, independent of stick precision and profile speed. Enforce the wheel cap too. At the default rate and 0.5 m/s cap, a 20 ms first step requests 0.025 m/s and steady demand reaches 0.5 m/s in 0.40 s.

On release, direction change or stick deflection, clear ramps immediately and neutralize both drive and steering in that cycle. Keep both neutral through DRV-04 rearm. Never carry stick demand through the exit. An eligible X press takes priority over POV and follows DRV-06 instead. Ignore Y during X or POV, including exit cycles. A fresh Y press in armed stick control with centered sticks, zero ramps, stationary wheels and released POV sets manual forward to current heading. Leave pose and yaw unchanged. Reject ineligible presses until released.

**DRV-04 • Arming.** Only enabled teleop with the correct controller, fresh valid DS input and all safety gates satisfied can authorize manual motion. Auto and Test remain neutral. Dashboards cannot command outputs. On boot, mode change, interruption, input loss, stale request, fault or rearm entry, neutralize and clear demand, ramps, locks, driver qualification timers and pending edges. Discard held controls. Require 250 ms of consecutive fresh neutral samples starting after teleop enable, command ownership and recovery. Authorize only a new command on a subsequent valid sample.

Centered means raw left stick magnitude and absolute right X each ≤0.05. Neutral also requires left trigger ≤0.4 and released bumpers, POV, X, Y, Start and Back. Use these definitions for all control gates. Time holds using distinct input packets, never cached repeats. Reset on invalid identity, disconnect, nonneutral sample or excessive gap. For each disabled action require its own release and neutral interval in disabled mode, then its single clean edge with other controls neutral. Consume all disabled action latches on any attempt including a chord. Never carry a button edge across modes or recovery.

**DRV-08** Phoenix owns the pose and heading. Let θ be estimator heading and α the heading of manual forward in the same frame. Rotate the driver translation by α − θ for a robot-relative request, leaving angular velocity unchanged. Bypass that rotation for POV. Never add a second perspective transform in Phoenix. In LOCAL latch initial valid forward, preserve any Y correction through disable and never infer absolute pose from alliance. A verified field reset while disabled requires a known alliance and initializes α toward the opposite wall (blue −X, red +X for the cited beta). While disabled, change FIELD perspective only on a confirmed alliance change or verified reset. Warn on unknown alliance and retain the last usable reference. Preserve yaw and Y adjustments through ordinary disable. Latch at enable and defer late alliance data until disabled. Verify ±90° and 180° cases for both alliances and Y reset independently.

**DRV-10 • Reference integrity.** Implement Y by updating the application reference only. Never call seedFieldCentric, resetRotation, pose or gyro reset for Y. Explicitly set the vendor request perspective to avoid the default operator transform applying twice. With LOCAL reference zero and heading +90°, initial forward must request robot −Y. After stationary Y it must request +X with unchanged yaw and pose.

Treat gyro restart, stale heading or a discontinuity beyond the physically plausible rate plus measured uncertainty as reference loss. Use wrapped differences so +179° to −179° is a 2° change. Invalidate previous reference and absolute targeting. Require restored healthy stationary feedback and explicit disabled operator acknowledgement of current forward before relatching LOCAL, then fresh teleop rearm. Once stationary and healthy, start a new disabled neutral interval of 250 ms with Start released, then accept a fresh Start press. Keep the heading fault latched until acknowledged, but allow this disabled recovery path while manual drive remains inhibited. Require stationary wheels and no simultaneous selector action. Consume the press without changing speed profile. Require Start released for teleop rearm. If disabled edges cannot be observed, keep recovery inhibited until a validated acknowledgement path exists. Require a separate verified reset to restore absolute pose. Never carry a held acknowledgement across a fault.

## 5. Failure behavior and power

**SAFE-01 • Motion gate.** A single final output owner checks CFG-12 authority, mode, driver, request freshness, hardware readiness and all active faults every cycle, including cycles without a command. Boot inhibited. Require verified geometry, identities, feedback sources, sensor orientation, offsets, directions and protection for integrated drive. Pending or unknown critical status inhibits. Apply SAFE-07 on any gate failure. Discard outstanding commands, ramp and lock state, invalidate old request generations and require DRV-04 rearm after all causes clear. During qualification the default command submits a fresh zero-intent heartbeat each cycle. Check heartbeat freshness while qualifying and demand freshness once armed. Hold outputs neutral throughout qualification. Waiting for neutral is a state, never a new fault. Reset the qualification interval on heartbeat loss or a failed prerequisite, never simply because motion is still inhibited. A command finishing or being interrupted cannot hand a retained demand to its successor.

**SAFE-02 • Heading.** Stop on missing, stale, reset or discontinuous heading. Follow DRV-10 before rearm when reference integrity is lost. Ship without gyro-free driving. A future recovery mode requires demonstrated gyro-independent control, explicit selection from neutral, Checkout caps and a visible mode warning. Never change frames under active input. Unknown alliance or absent vision preserves a healthy manual reference.

**SAFE-03 • Time and validity.** Before the relevant powered test record each critical signal’s expected period, maximum source age, validity flags, clock mapping and recovery test. Set reviewed limits for DS packet gaps, control-loop gaps and request age. Reject invalid status, nonfinite data, expired inputs, time regressions and impossible future times. Use advancing source timestamps or packet counters with documented latency bounds. Polling a cache or resending a request cannot renew its age. Require successive fresh DS packets covering the entire rearm interval. Restart qualification after any invalid sample or excessive gap. Test request expiry with a running scheduler separately from a stalled loop.

**UNREVIEWED • Desktop fixtures only.** Use these provisional values for repeatable SIM and fake-device tests from M1. Keep them out of DEV and COMP. Before powered use, replace each applicable blank with a reviewed value based on the installed stack, measured timing and stopping margin. Never promote a default automatically.

| Check | Synthetic starting value |
|---|---|
| Age at final gate of demand or zero heartbeat | 40 ms maximum. A missing current-cycle submission fails immediately. |
| Distinct Driver Station packets | 60 ms maximum between arrivals and since the last fresh packet |
| Application loop | 40 ms maximum between cycle starts |
| Required periodic drive and gyro feedback | Simulate 20 ms period and 60 ms maximum source age |
| Gyro discontinuity (DRV-10) | Maximum absolute wrapped change = 720°/s × elapsed source seconds + 2°. Compare successive fresh samples only. |
| Disabled configuration (SAFE-08) | Three attempts total per device operation including the first. One shared 500 ms deadline per operation including calls, waits and readback. |

**Select real limits.** Use OBS-04 timing runs, including startup separately, idle, representative driving, heavy logging and network traffic, CAN load and garbage collection. For loop gaps, distinct packet gaps, request ages and source ages record median, p99, maximum, missed samples and clock uncertainty. Measure configuration attempts separately. Check controller centering noise and gyro deltas at rest and during known turns. Start with disabled measurements and reviewed conservative fixture bounds. Refine with secured evidence before floor use and repeat under load before increases. Budget detection, output removal and coast together against TEST-02 time and distance limits. If healthy jitter and safe stopping leave no margin, fix the cause and repeat. Never widen a limit just to pass.

Use one monotonic time base after clock conversion. Accept equality for age, gap and angular bounds. Test just below, at and above each limit, including packet arrival after a gap and heading wrap. At or after the configuration deadline, reject late success and start no further attempt. Bound each call by remaining time. Stop retries on enable, exhaustion or a permanent error. Require explicit disabled maintenance to start again after failure. Test attempt and time exhaustion independently. These checks cannot replace SAFE-05.

**SAFE-04 • Fault scope.** Critical inputs include DS and driver identity, connection and controls, heading, wheel speed and position, azimuth and required encoder health under the selected feedback mode. Verify the intended 13 CAN 1 devices. Investigate extras and reject conflicting identities. One failed corner stops all four. Treat CAN 1 loss, controller reset, failed output dispatch, confirmed system brownout and actual drivetrain protection shutdown as faults. Require restored communications, healthy feedback and verified protection before rearm. Invalidate affected configuration immediately on reset, even if fresh data follows. Reapply and verify while disabled. Invalidate pose continuity across sensor resets or gaps with unknown displacement. Rebaseline while stationary before using deltas and require a verified reset before absolute navigation.

Missing optional telemetry, PDH communications, dashboard, log storage, channel labels, inertia or future features alone are advisory. Keep healthy manual control available. Contain telemetry failures outside the output path.

**SAFE-05 • Independent expiration.** Before C2 document the path from Java demand through Phoenix background updates to controller firmware. Set maximum elapsed times from fault onset to output removal and to physical rest under specified test conditions. Identify independent expiration or disable coverage for the application stall, including continued DS traffic and vendor retransmission. A scheduler timer cannot cover its own freeze. Unknown coverage restricts work to discovery, desktop and approved secured fixture validation.

At C2 test DS loss, paused Java updates with DS connected, single-device isolation and bus loss separately using approved fault injection. Include reconnection with sticks held and verify no stale output returns. Use a dedicated observer with independent power cutoff and abort on any exceeded bound. Record fault onset, last accepted command, independently observed output removal and coast duration per TEST-02. A logged zero cannot establish that the motors stopped. Missing evidence or failed bounds block floor tests. Repeat after relevant updates.

**SAFE-06 • Diagnosis.** Log every concurrent cause, device or corner, age and recovery transition. Display the highest-priority action on DS and Elastic, prioritizing stop failures, configuration, feedback, driver and then rearm. Use stable codes including CONFIG_CONFLICT, CONFIG_INCOMPLETE, DRIVER_LOST, CAN1_LOST, MODULE_INVALID, GYRO_INVALID, OUTPUT_FAILED, POWER_TRIP and WAITING_FOR_NEUTRAL. Report profile rejection separately. When waiting for neutral, name each blocking control, its raw value and threshold, including drift inside the movement deadband. Check controller calibration or replace a drifting device before changing thresholds.

**SAFE-07 • Stop contract.** Select vendor-supported actions for the installed release. Verify each row at C2. The [inspected alpha source](https://maven.ctr-electronics.com/release/com/ctre/phoenix6/wpiapi-java/26.70.0-alpha-2/wpiapi-java-26.70.0-alpha-2-sources.jar) gives no stop guarantee for Idle. Idle, null, silence and X-lock alone are insufficient.

| Event | Required behavior |
|---|---|
| Ordinary stick release | DRV-09 deceleration, then zero drive and hold azimuth |
| Accepted POV released, redirected or interrupted by stick motion | Immediately neutralize propulsion and steering through fresh rearm (DRV-03). No active azimuth hold. |
| Enabled fault, lost driver, interruption or unauthorized mode | On first detection bypass ramps, replace retained vendor request and explicitly neutralize propulsion and steering on every reachable controller. Maintain neutral through inhibition. Prevent asynchronous writers from restoring demand. |
| Partial or failed write | Attempt neutral on all reachable devices even after one error. Latch OUTPUT_FAILED, report failures, require investigation while disabled and verified recovery. |
| Disabled | Hardware disable plus cleared application and vendor demands. Verify no motion on re-enable before fresh authorization. |
| Frozen loop or unreachable device | Independent expiration per SAFE-05. Stop reachable devices when control remains available. Verify controller behavior through loss and restoration. |

**SAFE-08 • Configuration.** Restrict blocking configuration to controlled initialization and disabled maintenance outside periodic control. Skip redundant writes. The inspected drive neutral-mode call can wait 100 ms. Keep outputs inhibited through pending, partial or failed writes. Verify acknowledgements and effective readback after Phoenix construction, changes and resets for drive and steer separately. Include gains, ratios, feedback source and device pairing, offsets, inversions, current limits and enable bits, neutral modes and license-dependent settings. Verify brake restoration after pit coast.

**Phoenix configuration trap.** Keep the approved values immutable and pass separate copies to each device. The [inspected Phoenix alpha](https://maven.ctr-electronics.com/release/com/ctre/phoenix6/wpiapi-java/26.70.0-alpha-2/wpiapi-java-26.70.0-alpha-2-sources.jar) writes SlipCurrent into the drive stator limit and torque peaks during swerve construction. Comparing readback with that mutated object can falsely pass 100 A when 50 A was approved. While disabled, restore the reviewed current settings where necessary, preserving other fields. Refresh each device into a separate result and compare against the original approved values, including applicable torque peaks and both limit enables. On transient timeout, retry only in disabled setup with reviewed attempt and total time bounds per SAFE-03. Log attempts. No successful, matching readback means no integrated motion. Repeat after resets. Reapprove tuning under CFG-12.

**PWR-01 • Power.** Explicitly register the assigned REV PDH with AdvantageKit or log through supported WPILib IO. Log voltage, total and channel current, energy where supported, motor supply and stator currents separately, temperatures, brownouts, resets and CAN errors. Mark stale or unsupported readings unavailable. Record battery ID, minimum voltage and peak current per run. Review wiring, breaker and manufacturer limits and verify enabled hardware protection before powered checks. Apply PWR-03 for sag and trips. Distinguish normal current limiting from a protection shutdown.

### Power under combined load

**DEV scope.** Build monitoring, per-motor protection, trip handling and tests now. Do not build a robot-wide power allocator. Keep future mechanism decisions in the design until the loads exist.

**PWR-02 • Protect each circuit.** Stator current affects motor torque and heating. Supply current is drawn from the battery side. Review both against motor ratings, traction, temperature, wiring and breaker time-current curves. Keep physical protection. Never rewrite limits in the drive loop. Use the [CTRE guide](https://v6.docs.ctr-electronics.com/en/stable/docs/hardware-reference/talonfx/improving-performance-with-current-limits.html) and the selected firmware documentation.

Record whether the sustained supply limit actually reduces current. In Phoenix 26.70.0-alpha-2 the default lower stage of 40 A after 1 s gives no reduction at the §3 references of 40 A drive or 30 A steer. A zero lower time disables that stage. Choose explicit settings and check repeated and sustained loads before relying on them.

Four drive and four steering supply limits sum to 280 A on paper. Actual draw depends on load and speed. Use PDH total once, with channel and motor readings to explain it. Never sum stator currents as battery demand, divide the main breaker rating among motors or impose a blanket speed or wattage cap.

**PWR-03 • Separate warning from shutdown.** Keep supported SystemCore brownout and recovery settings. Never lower protection to gain speed. Verify the board supply path and the installed trip signals under SYS-05.

| Condition | Response |
|---|---|
| Healthy or ordinary current limiting | Keep the original drive request within its existing limits. Record limiting duration where available. |
| Sag without a trip | Log dips and warn on sustained low voltage. No automatic DEV derating. |
| Missing optional voltage or PDH telemetry | Show unknown for that source. Preserve healthy drive. Never infer spare capacity. |
| Confirmed system brownout or drivetrain protective shutdown | Report POWER_TRIP immediately, apply SAFE-07 and clear demand and pending starts. |
| Invalid required protection status | Inhibit under SAFE-01. Identify the missing evidence. Never accept a cached healthy value. |
| Future local mechanism trip | Secure that mechanism. Inhibit drive only if shared safety, supply or drive health is compromised. |

Use controller input voltage for the advisory warning. Enter at or below the warning threshold for its dwell. Clear at or above a higher recovery threshold for its dwell. Hold state in between. Reset the relevant timer on any break in the qualifying condition. Missing, stale or invalid samples interrupt both timers and show unknown until fresh. Require finite positive thresholds and durations. Missing or invalid optional settings disable only the warning and must be visible. Never debounce a confirmed trip.

On recovery require trip clear, healthy devices, verified protection and fresh DRV-04 arming. Apply SAFE-04 after resets and DRV-10 for lost heading. Returning voltage alone cannot restart motion. A reboot starts inhibited.

**Short trips.** Verify the actual trip indication before powered C2. A trip can clear between Java samples. A polled boolean can miss it, and a counter alone cannot prevent retained output before Java responds. Under SAFE-05 verify independent disable and no restart on restoration, plus an interruption indication or equivalent behavior requiring fresh authorization. Use supported simulation with platform evidence or safe independent measurements. Unknown coverage restricts integrated work to approved C2 fixture testing. Never induce a real brownout to prove this.

**PWR-04 • Measure overlapping demands.** On DEV test all four modules with electronics running. For each new action, add a row before approving simultaneous operation. Use the same record for planning and results. Label estimates and replace them with chassis evidence.

| Action | Peak supply A and duration | Sustained A and duty | Overlap | Safe stop or hold | Allowed delay or ramp | Evidence |
|---|---|---|---|---|---|---|
| Drive and steer | | | Controller and radio | SAFE-07 | No added delay | |
| Future action | | | | | | |

Compare individual and combined runs using time-aligned readings. Include loads outside PDH coverage. If margins fail, inspect battery, connections, traction, gearing and settings first. Preserve simultaneous operation when it passes. Prefer adjusting a discretionary startup surge over reducing steady speed. For example, a future flywheel may ramp more slowly if it still meets its readiness deadline.

**PWR-05 • Only when adding mechanisms.** Before granting a high-draw start, validate overlap with permitted drive demand throughout startup, running, holding and coast. An idle drivetrain can accelerate next cycle. Require either evidence unrestricted overlap is safe or a tested response that reduces discretionary load in time. Otherwise withhold the unverified combination.

If coordination is necessary, specify one simple decision using logged inputs, existing loads and all new requests together. Define mode priorities, ties, timing, recovery and timeouts. Safety stops win. Preserve controller and radio supply, steering, braking and required load holding within protections. Provide safe mechanical fallback where loss of power is dangerous.

Adjust only approved discretionary starts or ramps. On missing data use a validated fallback for active loads and withhold unverified additional starts. Discard expired, released, interrupted, disabled or faulted requests. Log requested and actual response, delay and reason. Subsystems retain output ownership. Drive derating needs a separate amendment with measured justification, driver feedback and tests.

**PWR-06 • Acceptance by stage.**

- **A, configuration.** Test the SAFE-08 overwrite, independent readback, transient timeout, exhausted retries and failed restoration. Wrong settings must block motion. Verify recovery after correction. Check effective sustained settings and timing boundaries where applicable.
- **A, healthy operation.** Use identical timestamped forward plus yaw inputs. Compute expected nonzero commands independently from DRV-05 and DRV-09 including wheel desaturation. Compare actual requests and timing to that reference with normal telemetry, stale PDH, sag and simultaneous current limiting. Comparing two equally capped runs is insufficient. Test warning boundaries, brief dips, interrupted dwell and recovery.
- **A, faults.** Inject trip state separately from voltage. A simulated voltage change may leave the brownout flag false. Test a trip during warning dwell, a latched event between samples, stale required status and one drivetrain motor shutdown. Check both axes neutral on reachable modules, held-stick rejection, fresh rearm and successful new demand. Replay decisions. Desktop tests cannot prove physical output removal.
- **B–C2.** Inspect battery condition, terminals, connectors, main disconnect, protection, wiring and heat damage before power. Use approved battery checks. Verify settings and stop paths under SAFE-05 and TEST-02. Never deliberately short, stall, trip a breaker or brown out the robot.
- **D–F.** Use approved bounds, serviceable batteries and a spotter. Increase demand gradually. Repeat acceleration, steering with translation and yaw, braking and representative duty cycles. Record starting battery condition, voltage minimum and duration below thresholds, peak and sustained draw, temperatures, resets, time to speed, steering error and stopping distance. Compare with declared margins and performance targets. Abort on exceeded bounds, unexpected trips, resets, loss of control or unsafe heating. Investigate before repeating.
- **New loads only.** Test both start orders, simultaneous starts, acceleration during an active mechanism, loss of telemetry mid-run, cancellation, timeout and recovery without repeated cycling. Check mechanism deadlines and driver response.
- **Approval.** Require measured margin, no unexplained resets or trips and results inside reviewed tolerances. A gap holds the affected increase or combination. Preserve separately verified operation where dependencies remain valid. Repeat affected checks under CFG-10 and CFG-12.

## 6. Visibility, replay and simulation

**OBS-01** In the nominal 20 ms application loop capture coherent timestamped copies of controller, mode, alliance, configuration, faults, pose, gyro and module state. Process AdvantageKit inputs before computing requests. Log ownership, reference frame, limits, requested versus applied chassis and module targets, measured motion, inhibit reasons, command age and overruns. Preserve native high-rate odometry. Verify time units explicitly, including nanoseconds where applicable. Do not change every CAN signal to the application rate.

**OBS-02** Elastic at approximately 10 Hz shows profile, ready or first blocking reason, speed mode, reference, gyro health, battery and warnings. AdvantageScope shows all four module vectors, pose, current, temperatures, bus health and command history. Capture transitions immediately. Verify network load, free space, log retrieval and behavior with missing or full storage. Keep logging off the critical motion path. Provide Driver Station warnings when dashboard unavailable.

**OBS-03** Replay recorded pose and feedback through the same decision code using logged time and inputs. Compare mode, inhibits and requested velocities cycle by cycle. No hardware writes or live tunables. Replay checks application behavior, not Phoenix estimator reconstruction.

**OBS-07 • Drive decision replay.** Start at the first disabled drive evaluation with the same known initial drive state, configuration, stage limits and schema. Log the starting state once, including reference, selected profile, latches, timers and previous demand. Replay contiguous samples through the production drive decision and final gate using a no-write adapter. Supply recorded sequence, timestamps, raw controls, packet freshness, controller identity, mode, alliance, sensor and power observations, scheduler ownership and interruption events, command submission presence and time, and external IO results when originally observed.

Recompute button edges, profile selection, shaping, reference changes, timers, permission, stop reasons and final requests. Never feed back recorded answers or reload state each cycle. Missing starting state, incompatible inputs or a dropped cycle invalidates the comparison. No recreation of controller boot, WPILib scheduling or vendor estimation is required. Test actual bindings, scheduling, interruptions and dispatch separately under TEST-01.

**SIM-01** SIM has its own labeled synthetic geometry and battery. Model steering response, wheel dynamics, chassis motion, encoder and gyro measurements, approximate current and voltage sag. Commands must not directly become measurements. Inject sensor dropout, stalls, disconnected controllers and bad configuration. Document model limitations.

**OBS-04** All application decisions read logged immutable snapshots, including actual time deltas, tunables, raw button levels, configuration and health. No live clock, asynchronous mutable state or vendor reads in replay decisions. Log observed values separately from requests. Over 5 minutes of representative load report loop median, p99, maximum, missed deadlines, CAN utilization, errors, storage growth and dropped samples. Initial DEV acceptance targets are p99 application execution below 20 ms, no consecutive overruns and no missing control samples with healthy storage. Repeat with simulated failed storage and disconnected viewers. Verify control remains responsive, issue one persistent warning and avoid blocking retries.

**SIM-02** Maintain independent physical ground truth. Integrate simulated wheel dynamics and sensor measurements before estimation. Never feed truth pose to the estimator. Change estimator wheel radius alone by +10% on a straight ideal run and verify approximate +10% distance error. Separately inject steering offset, gyro sign error, signal loss, slip and voltage sag. Compare reported estimate, truth and resulting requests.

**OBS-05 • Evidence chain.** Record raw demand, shaped demand, permission and reason, dispatched request, vendor-reported targets, measured module states and estimated chassis response separately with validity and timestamps. Phoenix setControl returning void supplies no acceptance evidence. Report unavailable targets as unknown. Use structured events for timing. Tag logs with unique run ID, time when available, build, stack, configuration digest, battery, stage and profile. Reproduce decisions from original profile and timestamps, reject incompatible replay schemas explicitly.

**OBS-06 • Storage.** Check board-specific [storage risks](https://github.com/wpilibsuite/SystemcoreTesting) and [logging limitations](https://github.com/wpilibsuite/SystemcoreTesting/blob/main/AdvantageKit.md) before choosing media. On affected early units avoid unreliable USB media. Do not depend on match metadata or delayed console output. Measure bytes/minute, estimate remaining minutes and verify retrieval across clean shutdown and restart. Test missing/full media using a controlled fixture without endangering existing logs.

## 7. Acceptance and build sequence

Apply PWR-06 at each applicable stage. For each row record requirement IDs, profile revision, commit, operator, date, expected and actual result, log location and pass/fail. A desktop pass never signs off physical motion. Numeric checkout targets are initial team review targets, not league rules.

| Stage | Test and evidence required to advance |
|---|---|
| A • Desktop | Clean build with incomplete DEV. Test silent reserved ports, misplaced devices, CAN 0 telemetry loss without drive lockout and CAN 1 feedback loss with drive inhibition. Reject conflicting addresses, wrong profile, invalid geometry and missing offsets. Simulate combined motion, stop, disable, late alliance, invalid feedback, controller reconnect with held sticks and dashboard loss. Test all profile caps with diagonal input, rejected upgrades, held bumpers across enable, disabled reset and unchanged POV speed. Replay the same requests within documented numeric precision. |
| B • Disabled discovery | Before energizing inspect battery, main breaker, supply, wire and breaker sizing, accessible disconnect, termination and firmware against current rules and manuals. Verify physical port labels and termination at both ends of each populated bus against installed hardware documentation. Confirm CAN 0 sees the PDH and CAN 1 sees all 13 listed devices. Investigate extras per SAFE-04. Verify FD support before selecting FD. If unavailable, use classic CAN on CAN 1 only after verifying vendor support, signal rates, bus load and timing margins. Otherwise keep integrated motion inhibited. Discover one device at a time using supported vendor tools. Read sensors without constructing an incomplete drivetrain. |
| C • Module checkout | Secure chassis, clear wheels, assign one control owner. Verify applied hardware protection, independent cutoff and reviewed jog bounds before motion. Use supported vendor tools under supervision for individual motor checks. Align forward using vendor procedure, record offsets and verify after reboot. Check drive/steer signs and gyro mounting. Target settled steering error ≤3°. |
| C2 • Secured integrated fixture | End vendor control and verify exclusive application ownership, physical disable access, wheels clear and reviewed low-energy test bounds. Complete TEST-02 before floor motion. |
| D • Integrated checkout | Verify stop and rearm before floor tests. Use a clear area and spotter. Start at reduced demand, measure floor stopping distance and abort if bounds fail. At checkout limits test forward, left, CCW, diagonal, POV and Y reset. At 90° yaw verify field forward remains fixed. Exercise both alliance references in simulation. Confirm no motion in Auto/Test. |
| E • Characterize | Measure wheel radius, 3 m straight run and return after 360° turn. Initial targets ≤5% distance error and ≤3° heading error. Log steering response, acceleration, braking, supply sag, peak currents, bus utilization and thermal behavior. When changing radius or other operational settings, reissue a restricted permit under CFG-12, repeat affected fixture and Checkout tests, then verify distance using the final settings before advancing. Review before raising caps. |
| F • Practice | Repeat under normal limits with representative logging. Compare outputs with replay. Demonstrate driver diagnosis and rollback to the archived build. Record unresolved issues and obtain driver and mentor sign-off. |

**REL-01** Archive executable, configuration, dependency locks, clean/dirty Git state, image, firmware, logs and rollback procedure per robot. Rehearse restoring the last known good matching profile with robot disabled and verify identity before enable.

**TEST-01 • Production path.** Run the same controller bindings, default command, safety logic and final IO dispatch as deployment with fake IO. Demonstrate a valid DEV drive request reaches the adapter. Test incomplete and conflicting profiles, replacement invalidation, missing packaged data, wrong identity, harmless extras, single-corner loss and reboot. Select Normal, wait 500 disabled cycles, enable and verify persistence. Test DEV reset once, COMP retention, held and simultaneous bumpers, X-lock release with deflected sticks, precision release, POV precedence and heading reset. Test stale requests and missing diagnostics independently. Replay must match discrete decisions exactly and continuous application requests within 0.000001 SI units for the same logged samples. Test absent and outdated permits, invalid caps, rejected Full, fixture ceilings and restored old packages after replacement. Replay disabled selection through enable, interruption and rearm at accelerated speed without a live HID or wall clock. Detect a dropped cycle. Record unit, integration, simulation, replay and physical results separately.

**TEST-02 • Physical sign-off.** In C identify each motor and encoder physically by corner, inspect magnet, record raw forward reading, positive direction, offset convention and single applying layer. Check a known quarter turn and cold restart. In C2 confirm applied settings, no startup movement, positive wheel direction, strafe, tangential rotation and coupling compensation during pure steering. Under approved fixture procedures, check each applicable SAFE-07 event separately from nonzero translation and from nonzero rotation where supported. Test POV exits from forward and reverse translation only. Verify both drive and steering neutral on POV release, redirection or stick deflection. Test eligible X preemption separately under DRV-06 with active steering when healthy. For each event record fault onset or release time, source time, last valid request, measured output removal, coast duration, preapproved bound and result. Missing evidence or failed bound blocks D. For ordinary stick release measure the ramp to zero drive and verify continued azimuth hold instead of requiring steering output removal. For faults measure removal on both axes. Record electrical and physical stops separately. Repeat after relevant changes.

**Driver check during D and F.** In SIM first, then within approved limits, have a driver predict and try stick release, D-pad exit, X release and precision release. Check perceived lag, instructions and unintended restarts. Test reconnect with held demand and heading recovery in SIM and on the secured fixture under the approved plan. Record driver feedback, time to regain control and observed messages. Hold progression on unsafe or unexplained behavior. Keep DRV-04 rearm until a reviewed change passes regression and physical checks.

**TEST-03 • Regression cases.** Use production dispatch with fake hardware.

- Verify deadband at 0.099, 0.10, 0.101 and full stick across all selectable profiles, with and without precision. Checkout precision must request 0.175 m/s at steady full stick. Cardinal and diagonal unit demand must ramp to zero in 0.20 s at the starting translation setting within one cycle.
- At 20 ms, start settled at 0.90 after deadband with precision scale 0.35. Release the trigger and reduce the stick to 0.88. The raw scaled target becomes 0.33088. The shaped magnitude must stay at or below 0.315. Hold 0.88 through scale recovery, decrease gradually to zero, then command again. Repeat for rotation, diagonal motion, reversals and irregular valid intervals. Verify a held reversal ramps in the new direction after reaching zero and steady input throughout release still accelerates normally. Test a resting 0.07 stick that blocks arming with a useful message.
- Compare actual stopping on the floor before raising limits.
- Test both POV directions, first and steady requests, reduced caps and precision. Release during acceleration and at speed. Change direction or deflect a stick. Verify immediate two-axis neutral on every module, no queued demand, held-stick rejection and fresh rearm. Test X preemption, high-speed opposite POV rejection, diagonal POV, X plus Y, wheel disturbance after lock, X release into held sticks and trigger reconnect.
- Test stale Start presses and rejected acknowledgements while moving. Test both alliances with nonzero vendor perspective, gyro wrap and reset during Y, cached neutral packets, partial neutral writes, wrong device pairing, brownout, missing targets and failed dispatch.
- Test boot and stale-request recovery through 250 ms of qualifying zero heartbeats, one missing heartbeat, held Back, Back with Start or a bumper, precision release while centering without speed increase, POV and Y during residual slew, premature Start, combined diagonal and full yaw, delayed vendor retransmission, isolated device recovery, pose invalidation after reset and one failed neutral output.
- If disabled button edges are unavailable on the installed DS, document the limitation and keep Checkout until supported.

**TEST-04 • Handoff.** At each delivery, independently verify the applicable subset of the DOC-01 diagrams, offline pit instructions and blind desktop fault cases in coding guidelines §8. Record outcomes against the tested revision. For separate student acceptance, require a student to trace one movement request and diagnose a missing corner from driver messages and a log. Recheck applicable rules before COMP. Future autonomous requires an explicit amendment assigning mode ownership before enabling outputs. Repeat independent drive tests with each optional subsystem absent and faulted.

**DOC-01** Follow the delivery schedule in coding guidelines §8. In the robot project, deliver the README with Mermaid diagrams, `DEBUGGING.md` and `PIT_GUIDE.md` as defined in coding guidelines §8. Update them with the behavior they explain. Deliver student instructions for clean build and rollback, hardware, architecture, commissioning, configuration status, simulation, logs and troubleshooting. Include one stick-to-output walkthrough and symptom checks for slow profiles, wrong wheel direction, incorrect heading, missing PDH, absent logs and intermittent CAN faults. Use simple WPILib commands and focused adapters. Avoid extra schedulers, generic event buses and speculative hardware. Test each future feature absent and faulted before integration.

## 8. Competition handoff

**NEXT-01** Reuse tested source, requirements and regression tests. Start COMP with blank installation fields and cleared approvals. Confirm current season rules, platform compatibility, motor models and gearing. Remeasure module geometry, offsets, electrical assignments, mass, wheel radius, center of rotation, braking and power under competition load. Repeat A–F including C2. A DEV log is comparative evidence only.

**NEXT-02** Add vision through timestamped pose observations with uncertainty and explicit frame conversion. Add autonomous through robot-relative speed requests requiring Drive. Apply PWR-04 through PWR-06 to each new load. Add mechanisms as separate subsystems with their own outputs and fault handling. Coordinated commands declare resource ownership. Each extension adds simulation, replay and independent failure tests. Do not instantiate absent systems. Keep manual drive usable when optional capabilities are absent.

**First milestone** — A student can start from a clean checkout, explain a motion inhibit, drive the development chassis field-relative, measure odometry error, retrieve a log and replay the driver decisions. Competition readiness requires separate evidence on the competition build.

## 9. Review traceability

The entries below map the 22 v1.5 final review scenarios to their primary v1.9 requirements. They track specification coverage only. Record implementation and hardware evidence separately.

| Review case | Concern | Primary requirement |
|---|---|---|
| A01 | Stop behavior | SAFE-07 |
| A02 | Fixture ownership | TEST-02 |
| A03 | Physical corner verification | TEST-02 |
| A04 | Heading recovery | DRV-10 |
| A05 | Stale inputs and resets | SAFE-03, SAFE-04, SAFE-08 |
| A06 | Independent chassis identity | CFG-11 |
| A07 | Blocking configuration | SAFE-08 |
| B01 | Driver perspective | DRV-10 |
| B02 | Stopping distance | DRV-09 |
| B03 | POV handoff | DRV-03 |
| B04 | Precision deadband | DRV-02 |
| B05 | Controller transitions | TEST-03 |
| B06 | Speed approval | CFG-12, DRV-05 |
| B07 | X-lock latch | DRV-06 |
| C01 | Release compatibility | SYS-05 |
| C02 | Applied protection | SAFE-08 |
| C03 | CAN fault isolation | CAN-03 |
| C04 | Dispatch evidence | OBS-05 |
| C05 | Storage continuity | OBS-06 |
| C06 | Independent simulation and replay | SIM-02, OBS-07 |
| C07 | Configuration interview | CFG-04 |
| C08 | Student and competition handoff | TEST-04 |
