# Team 4564 • SystemCore drivetrain foundation v2.2

**Adopting v2.2 from v2.1.** The vendors now support a shared Beta 1 release. SYS-03 and SYS-05 replace the Alpha 7 baseline. CAN-01 moves the planned drive network from S1 to S2 to allow later CAN FD trials. SYS-05, CAN-02, SAFE-04, SAFE-06 and stages A–B follow the configured port. SIM-02, OBS-02 and TEST-01 add a live 3D comparison at M5 so students can see odometry errors. Existing M2 projects keep their Drive view and extend it under [SIM-03](#the-2d-drive-view) through the target milestone. Practice also adds the M5 check. SAFE-07, SAFE-08 and PWR-02 retain their protections after rechecking Phoenix. For an existing project, migrate in an isolated copy using [M0](docs/implementation-workflow.md#m0--understand-the-requirements-and-check-compatibility). Repeat the desktop checks, disabled boot, network checks and affected commissioning tests before restoring motion approval. Update the worksheet and verify the actual wiring before changing an existing profile.

**First build — development chassis.** Students should be able to take an unwired chassis from a desktop simulation to a measured drive test, diagnose an unexpected move from a log, then reuse the software on another chassis. This is a design specification. No physical tests are claimed.

**Start here.** For simulation use only desktop fixtures. For a real robot, use the [worksheet](docs/drive-worksheet.md) and [measurement guide](docs/measurement-guide.md). A supported Tuner X export can save most of the typing. Nothing here authorizes a physical test.

## 1. Configure one chassis

**CFG-01 • Use the same software.** Keep one profile per physical robot and a short commissioning checklist in the robot project. Use DEV for the practice chassis. Create COMP only when the competition hardware is known. SIM has its own isolated test data.

**CFG-02 • Pick the target deliberately.** Build for one named real profile. Display and log that choice and the build revision. Never fall back to DEV. SIM and replay cannot open hardware. Check the target under CFG-11.

**CFG-03 • One source of truth.** Use a small typed configuration or one validated data file. Keep units in names or types. Unknown values stay unset. Zero offsets, legal ID zero and false inversions are real values. An incomplete profile must build, explain the gaps and leave external discovery available without constructing a drivetrain.

**CFG-04 • Ask only what is needed now.** Foundation needs no physical answers. For Practice, read the existing profile, worksheet and available device exports first. Ask once for missing items in the current worksheet step. Accept partial answers. Resume at the next relevant stage or when something changes. Never request a second transcription. Do not ask students to invent gains, timing margins, protection settings or test bounds.

**CFG-05 • Use Tuner X when available.** Check support for the selected controller, native buses and Phoenix release under SYS-05. Read supplied constants as data, without running generated code. Map recognized values into the selected profile during development. Show corner names, units, signs and changes before adoption. Keep the source file reference, version and calibration date once per import. Never copy a generated drivetrain constructor, foreign bus, speed limit or approval. No runtime importer or general Java parser is required. If unsupported, use the same fields manually. Resolve conflicts before dependent motion. Follow the [mapping checks](docs/measurement-guide.md#4-check-the-import).

**CFG-06 • Explain what is missing.** Reuse the profile validator. Show only missing, conflicting or invalid items, the affected activity and next action. Group by corner or system. For example, “FL encoder offset unknown. Calibrate at C before integrated drive.” A missing PDH channel label affects diagnostics only. No per-field history or generated Markdown report is required.

**CFG-07 • Commission in steps.** Use §7 as the checklist in `HARDWARE_COMMISSIONING.md`. State the target, current stage, checks passed, evidence and next hold. Record a result once and link to the test or log. Keep engineering checks separate from student measurements. A completed worksheet alone never enables motion.

**CFG-08 • Keep setup offline.** A student or coding agent can prepare the profile on a laptop. No AI, configurator service or interview runs on the robot. Never assign hardware addresses automatically or change devices during discovery.

**CFG-09 • Package the selected profile.** Include only the selected real configuration in the deployable build. Validate before opening devices and test from an empty working directory. Reject missing, malformed, contradictory or wrong-target settings. Show diagnostics even when the build cannot drive. Keep synthetic geometry and sample IDs out of the real path.

**CFG-10 • Three meanings.** Unknown means absent or disputed. Configured means entered or imported. Verified means checked on this chassis at the relevant stage. Use the checklist for evidence without a database of states. B confirms devices, C checks direction and calibration, C2 verifies integrated protection and D checks floor performance. On conflict preserve the earlier record for diagnosis, block dependent use and clear affected approvals. Recheck only what changed.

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

**CFG-11 • Verify the destination.** Compare the selected profile with an independently available target identifier before device construction. When unavailable, the team must check the labeled robot and intended controller against the selected build before deployment and confirm again disabled before use. Never assume a match or request serial numbers for desktop work. A failed or missing target check blocks motion.

**CFG-12 • Bound motion in the profile.** Default to motion off. Keep one reviewed maximum in the existing profile (off, secured fixture, Checkout or Normal) with applicable translation, rotation and wheel caps. No separate permit file, digest workflow or runtime approval service. Reject absent, nonfinite, nonpositive or excessive required caps and unsupported selections. Full stays locked. Validate at startup and enforce the lowest applicable caps at final dispatch every cycle. Driver controls cannot raise authority.

The team reviews the build and changes against the checklist before use. Cosmetic changes require a display and timing check. Changes to controls, calibration, protection, dependencies or unknown effects require lowering or clearing affected authority and repeating relevant tests. For example, recheck an axis sign on the fixture before floor use. Never allow an import to raise authority. Software cannot detect unreported replacements or stale offline approvals.

| Evidence already accepted | Highest new authority available for review |
|---|---|
| None through B | No robot application motion. C is supervised vendor checkout only. |
| A–C plus approved fixture plan and bounds | Fixture only, capped at the lower of approved fixture limits and Checkout |
| C2 passed | D then E at Checkout, subject to floor limits |
| D and E passed | F at reviewed Normal limits |
| F passed | Continued practice up to reviewed Normal limits. Full stays locked. |

After C and successful package and identity validation, allow disabled initialization on the secured fixture for SAFE-08 readback. Require successful readback before any powered C2 action. Repeat startup checks on each boot.

Use the most restrictive applicable translational, angular and wheel limits. Display fixture-only status prominently. A person must verify restraint before each fixture enable. The application cannot detect stands, unreported replacements or offline revocation. Keep the robot disabled during changes, withdraw superseded packages and verify the installed build and physical inventory against the current record before use or rollback. Never treat a restored build as current approval.

## 2. Platform and compatibility

**SYS-01** Create and build the matching SystemCore WPILib Java command-based project before copying the design. For existing projects verify the root and build before introducing changes. Target Java 25 subject to the selected release. Use Phoenix 6 native swerve, WPILib commands, AdvantageKit, AdvantageScope and a compatible Elastic driver view. Use WPILib REV PDH access where supported. Require REVLib only for an actual dependency. No camera, mechanism, path library or operator controller is required.

**SYS-02** Before committing to a hardware stack, document the compatible SystemCore image, FIRST Driver Station, JDK, WPILib, GradleRIO, Phoenix, device firmware, AdvantageKit processor/runtime and viewing tools. Pin the tested set with the build. Use a minimal probe to verify clean build, simulation, replay and a disabled target boot before enabling real outputs. If a matching combination is unavailable, identify the blocked feature and continue independent desktop work. Never combine incompatible alpha and beta packages.

The [2027 beta release](https://github.com/wpilibsuite/allwpilib/releases/tag/v2027.1-1.0-beta) changes field axes, lifecycle APIs and Driver Station compatibility. Check the [compatibility matrix](https://github.com/wpilibsuite/SystemcoreTesting), [Phoenix notes](https://github.com/wpilibsuite/SystemcoreTesting/blob/main/CTR-Phoenix.md) and [AdvantageKit migration guide](https://github.com/Mechanical-Advantage/AdvantageKit/blob/v27.0.0-beta-1/docs/docs/whats-new/migration-guide.md) at selection time. Recheck CAN naming, power logging, timestamp units and dashboard compatibility on upgrades.

### Release checkpoint • SYS-03

Use the [README version table](README.md#what-to-install) for new work. The matrix lists Phoenix 6 and AdvantageKit together for WPILib Beta 1. CTRE has ended alpha support. Match the controller image to the board and use FIRST Driver Station. Never mix release families. The Linux probe exercised the [AdvantageKit skeleton](https://github.com/Mechanical-Advantage/AdvantageKit/releases/tag/v27.0.0-beta-1) with Commands v2 and Phoenix, including desktop native libraries, simulated current-limit readback and generated inputs written to and read from both `.wpilogxz` and `.wpilog` files. Windows interactive simulation, drive decision replay and physical commissioning remain separate acceptance tests.

**SYS-04** Record source URLs, exact versions and evidence for dependency resolution, clean build, packaged profile, desktop launch, replay, disabled target boot, native CAN discovery and retrieved log. Keep unsupported combinations out of deployment. Run a minimal disabled target probe before integrated hardware work. Missing target access leaves hardware steps pending without blocking desktop development.

**SYS-05 • Select at project creation and on upgrades.** Compare official release notes, [vendor manifests](https://github.com/wpilibsuite/vendor-json-repo), downloadable Java and native artifacts, firmware matrices and current controller revision. Prefer the newest mutually supported stable set, then a supported beta. A release family label alone is insufficient. Record rejected combinations and reasons. Refresh an outdated snapshot when verified evidence changes. Require Phoenix and AdvantageKit, add REVLib only if a required feature needs it. Validate access to the configured native drive port, PDH on CAN 0, annotation processing, log round trip, desktop JNI and deployable packaging in a minimal probe. Cache the pinned dependencies and repeat the clean build offline. Record target-only evidence separately. Never auto-upgrade equipment.

**Stop feasibility at M0 (SAFE-05).** In the Phoenix source linked under SAFE-07, `SwerveDrivetrain.setControl` installs a request and `NativeSwerveRequest.applyNative` documents execution at the odometry rate. A stopped Java loop may leave native updates running. This observation establishes no firmware timeout. Check the selected versions before committing to a production design.

Trace each drive and steering path from the last fresh application command to the device. Record which component expires motion, its time base and bound, whether repeats renew it and what prevents restart. Cover a paused Java loop with Driver Station traffic, loss of that traffic, bus isolation and restoration. Cite vendor evidence or mark the path unresolved. Reject a design relying solely on a timer in the stalled loop. If unresolved, continue desktop work and approved secured investigation only. Record the alternative to test before relying on the design. Never claim floor readiness until TEST-02 verifies the installed path.

## 3. Hardware and starting settings

**HW-01** Four new [SDS MK5n](https://www.swervedrivespecialties.com/products/mk5n-swerve-module) reference modules with Kraken X60 drive, Kraken X44 steer, integrated Talon FX controllers, four CANcoders, a new Pigeon, REV PDH and planned Phoenix Pro licenses. Use the design constants below. Verify actual gearing, wheel size, feedback mode and devices before use. Only ask about exceptions.

**HW-02** Use the [worksheet](docs/drive-worksheet.md) for geometry and electrical assignments. For a centered rectangle derive each steering axis from half wheelbase and half track. FL is (+,+), FR (+,−), BL (−,+), BR (−,−). Otherwise measure signed X and Y for each axis from the chosen drivetrain center. Use meters internally. Reject duplicate positions, wrong signs, nonfinite values, invalid lengths and discrepancies between measured and imported geometry.

### Native SystemCore CAN allocation

**CAN-01** These are team assignments for DEV and the default COMP design. Centralize the role-to-port mapping in the hardware profile. Use the selected release’s native port API. The worksheet records planned wiring, with installation verification in stage B.

| Port | Role | DEV inventory | Network mode |
|---|---|---|---|
| CAN 0 (can_s0) | Power and general devices | REV PDH only | Classic CAN |
| CAN 1 (can_s1) | Primary mechanisms | Reserved | Unassigned |
| CAN 2 (can_s2) | Dedicated drivetrain | 4 X60, 4 X44, 4 CANcoders, 1 Pigeon | Classic CAN 2.0B at 1 Mbps |
| CAN 3 (can_s3) | Secondary mechanisms | Reserved | Unassigned |
| CAN 4 (can_s4) | Expansion | Reserved | Unassigned |

Store the drive port and mode in each profile. Start DEV on `CANPort.CAN_S2` with classic CAN. COMP may differ without changing drive logic. Reject unsupported combinations before device creation. Never switch automatically. The [Phoenix Beta 1 CANBus API](https://maven.ctr-electronics.com/release/com/ctre/phoenix6/wpiapi-java/27.0.0-beta-1/wpiapi-java-27.0.0-beta-1-sources.jar) supports `CANFD_CTRE` only on S2 with an experimental package. Leave FD off for initial driving. After a port or mode change, invalidate motion approval and repeat stages A–B and affected commissioning tests.

**CAN-02** Prefer globally unique IDs for serviceability. Validate actual conflicts per bus. Never automatically remap a missing device. Reserved buses have no required devices, periodic polling or missing-device warnings. Before activating a reserved bus, document device inventory, compatible mode, wiring order, termination and bandwidth budget. Keep future mechanisms off the configured drive bus.

**CAN-03** Record availability, utilization, errors and bus-off events per populated network in AdvantageKit where supported. Display trends by bus in AdvantageScope and identify affected devices in driver alerts. Mark unsupported measurements unavailable. Isolate fault response by dependency. Loss of PDH communications alone degrades diagnostics. Loss of required drivetrain feedback inhibits driving under SAFE-01. A future mechanism bus fault stops dependent operations while preserving healthy manual drive.

**HW-03** Use the four corner rows and Pigeon entry on the worksheet. Verify power source, conductor sizing, breakers, polarity, connectors, CAN termination and sensor power by inspection before energizing. Use the team's wiring plan. No duplicate wiring inventory is required. Enter the verified PDH ID when available. Confirm the installed PDH during B. Until then leave PDH data unavailable. Never guess an ID. Missing channel labels alone do not block healthy drive.

**HW-04** Check legal addressing for the actual bus, device manufacturer and type. Use native SystemCore CAN exclusively. No CANivore. Place all eight Talon FX controllers, four CANcoders and the Pigeon on one native bus. Configure the REV PDH explicitly on a compatible native port. Derive port selections from the wiring record. Never default to a guessed port or an external adapter. Verify termination, actual bus utilization, errors, device resets, licensing and signal rates under representative traffic. Verify native bus mode, supported synchronization and odometry rates against the installed Phoenix release. Verify selected feedback mode on every module. Use FusedCANcoder with required licenses. Permit a supported alternative only after validating it and displaying the active mode.

### Who supplies the rest?

- **Software team** checks the selected toolchain, feedback mode, clocks and device settings. Use SAFE-03 test defaults for desktop work and propose installed limits from measurements and vendor support. Record approved values in the profile.
- **Mentors and drive team** review electrical protection before power, jog bounds and cutoff before C, fixture limits and independent stop deadlines before C2, then clearance, stopping margin, battery and thermal limits before floor use. Missing required evidence blocks only the affected test. Follow SAFE-05, SAFE-08 and PWR-06.
- **Later tuning** uses §7 stage E for effective wheel radius and measured performance. Collect mass, inertia, bumper envelope, detailed channel mapping or network layout when needed for a specific feature or competition check. None is a required Foundation answer.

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

**SW-02 • Project organization.** Start from the selected WPILib Commands v2 template. Follow the [team package conventions](docs/coding-guidelines.md#organize-a-command-based-project). Make each subsystem, its commands, configuration and IO easy to find. Preserve SW-01 ownership and the order of input capture, scheduling and final dispatch through refactors. Record any proposed exception, its reason and the independent review decision before adopting it.

**SW-03 • Concurrent commands.** Give each independently controlled mechanism a subsystem owner. Commands must require the subsystems they control. Justify any additional reservation. Use WPILib compositions for coordinated actions. Check what the entire composition reserves from start to finish, including when one child ends early. Preserve independent operation whenever permitted. A valid scheduler owner alone cannot renew an old request. Define what each subsystem must do on completion, interruption, timeout, disable and fault before allowing concurrent motion. Apply NEXT-02 when adding mechanisms.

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

CFG-12 sets the maximum. Start with motion off, then the restricted fixture. The first floor profile is Checkout. After A–E including C2, the team may approve Normal at the lesser of 70% of the chassis translation limit and the reviewed Normal cap. Approach the approved limit gradually with a spotter and measured stopping margin. Profile caps limit requests. Measure actual response separately. Reject Full in every profile and stage file. Higher speeds require a future amendment with an incremental test plan, stopping distance, power evidence, space and rollback. Do not implement a trial mode.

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

**UNREVIEWED • Desktop fixtures only.** Use these provisional values for repeatable SIM and fake-device tests from M1. Keep them out of DEV and COMP. Before powered use, the software team must provide each applicable reviewed value based on the installed stack, measured timing and stopping margin. Never promote a default automatically.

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

**SAFE-04 • Fault scope.** Critical inputs include DS and driver identity, connection and controls, heading, wheel speed and position, azimuth and required encoder health under the selected feedback mode. Verify the intended 13 devices on the configured drive bus. Investigate extras and reject conflicting identities. One failed corner stops all four. Treat drive bus loss, controller reset, failed output dispatch, confirmed system brownout and actual drivetrain protection shutdown as faults. Require restored communications, healthy feedback and verified protection before rearm. Invalidate affected configuration immediately on reset, even if fresh data follows. Reapply and verify while disabled. Invalidate pose continuity across sensor resets or gaps with unknown displacement. Rebaseline while stationary before using deltas and require a verified reset before absolute navigation.

Missing optional telemetry, PDH communications, dashboard, log storage, channel labels, inertia or future features alone are advisory. Keep healthy manual control available. Contain telemetry failures outside the output path.

**SAFE-05 • Independent expiration.** Before C2 document the path from Java demand through Phoenix background updates to controller firmware. Set maximum elapsed times from fault onset to output removal and to physical rest under specified test conditions. Identify independent expiration or disable coverage for the application stall, including continued DS traffic and vendor retransmission. A scheduler timer cannot cover its own freeze. Unknown coverage restricts work to discovery, desktop and approved secured fixture validation.

At C2 test DS loss, paused Java updates with DS connected, single-device isolation and bus loss separately using approved fault injection. Include reconnection with sticks held and verify no stale output returns. Use a dedicated observer with independent power cutoff and abort on any exceeded bound. Record fault onset, last accepted command, independently observed output removal and coast duration per TEST-02. A logged zero cannot establish that the motors stopped. Missing evidence or failed bounds block floor tests. Repeat after relevant updates.

**SAFE-06 • Diagnosis.** Log every concurrent cause, device or corner, age and recovery transition. Display the highest-priority action on DS and Elastic, prioritizing stop failures, configuration, feedback, driver and then rearm. Use stable codes including CONFIG_CONFLICT, CONFIG_INCOMPLETE, DRIVER_LOST, DRIVE_CAN_LOST, MODULE_INVALID, GYRO_INVALID, OUTPUT_FAILED, POWER_TRIP and WAITING_FOR_NEUTRAL. For DRIVE_CAN_LOST show the configured port. Interpret CAN1_LOST in older logs as CAN 1 only. Report profile rejection separately. When waiting for neutral, name each blocking control, its raw value and threshold, including drift inside the movement deadband. Check controller calibration or replace a drifting device before changing thresholds.

**SAFE-07 • Stop contract.** Select vendor-supported actions for the installed release. Verify each row at C2. The [inspected Beta 1 source](https://maven.ctr-electronics.com/release/com/ctre/phoenix6/wpiapi-java/27.0.0-beta-1/wpiapi-java-27.0.0-beta-1-sources.jar) gives no stop guarantee for Idle. Idle, null, silence and X-lock alone are insufficient.

| Event | Required behavior |
|---|---|
| Ordinary stick release | DRV-09 deceleration, then zero drive and hold azimuth |
| Accepted POV released, redirected or interrupted by stick motion | Immediately neutralize propulsion and steering through fresh rearm (DRV-03). No active azimuth hold. |
| Enabled fault, lost driver, interruption or unauthorized mode | On first detection bypass ramps, replace retained vendor request and explicitly neutralize propulsion and steering on every reachable controller. Maintain neutral through inhibition. Prevent asynchronous writers from restoring demand. |
| Partial or failed write | Attempt neutral on all reachable devices even after one error. Latch OUTPUT_FAILED, report failures, require investigation while disabled and verified recovery. |
| Disabled | Hardware disable plus cleared application and vendor demands. Verify no motion on re-enable before fresh authorization. |
| Frozen loop or unreachable device | Independent expiration per SAFE-05. Stop reachable devices when control remains available. Verify controller behavior through loss and restoration. |

**SAFE-08 • Configuration.** Restrict blocking configuration to controlled initialization and disabled maintenance outside periodic control. Skip redundant writes. The inspected drive neutral-mode call can wait 100 ms. Keep outputs inhibited through pending, partial or failed writes. Verify acknowledgements and effective readback after Phoenix construction, changes and resets for drive and steer separately. Include gains, ratios, feedback source and device pairing, offsets, inversions, current limits and enable bits, neutral modes and license-dependent settings. Verify brake restoration after pit coast.

**Phoenix configuration trap.** Keep the approved values immutable and pass separate copies to each device. The [inspected Phoenix Beta 1 source](https://maven.ctr-electronics.com/release/com/ctre/phoenix6/wpiapi-java/27.0.0-beta-1/wpiapi-java-27.0.0-beta-1-sources.jar) writes SlipCurrent into the drive stator limit and torque peaks during swerve construction. Comparing readback with that mutated object can falsely pass 100 A when 50 A was approved. While disabled, restore the reviewed current settings where necessary, preserving other fields. Refresh each device into a separate result and compare against the original approved values, including applicable torque peaks and both limit enables. On transient timeout, retry only in disabled setup with reviewed attempt and total time bounds per SAFE-03. Log attempts. No successful, matching readback means no integrated motion. Repeat after resets. Reapprove tuning under CFG-12.

**PWR-01 • Power.** Explicitly register the assigned REV PDH with AdvantageKit or log through supported WPILib IO. Log voltage, total and channel current, energy where supported, motor supply and stator currents separately, temperatures, brownouts, resets and CAN errors. Mark stale or unsupported readings unavailable. Record battery ID, minimum voltage and peak current per run. Review wiring, breaker and manufacturer limits and verify enabled hardware protection before powered checks. Apply PWR-03 for sag and trips. Distinguish normal current limiting from a protection shutdown.

### Power under combined load

**DEV scope.** Build monitoring, per-motor protection, trip handling and tests now. Do not build a robot-wide power allocator. Keep future mechanism decisions in the design until the loads exist.

**PWR-02 • Protect each circuit.** Stator current affects motor torque and heating. Supply current is drawn from the battery side. Review both against motor ratings, traction, temperature, wiring and breaker time-current curves. Keep physical protection. Never rewrite limits in the drive loop. Use the [CTRE guide](https://v6.docs.ctr-electronics.com/en/stable/docs/hardware-reference/talonfx/improving-performance-with-current-limits.html) and the selected firmware documentation.

Record whether the sustained supply limit actually reduces current. In Phoenix 27.0.0-beta-1 the default lower stage of 40 A after 1 s gives no reduction at the §3 references of 40 A drive or 30 A steer. A zero lower time disables that stage. Choose explicit settings and check repeated and sustained loads before relying on them.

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

**OBS-02** Elastic at approximately 10 Hz shows profile, ready or first blocking reason, speed mode, reference, gyro health, battery and warnings. AdvantageScope shows all four module vectors, pose, current, temperatures, bus health and command history. At M5 publish and record the estimated pose and SIM-only truth as separate structured `Pose2d` values in the same frame, plus measured module vectors as a structured `SwerveModuleVelocity[]` in FL, FR, BL, BR order. Use AdvantageKit’s `NT4Publisher` and `WPILOGWriter` together in live SIM. Keep the viewer read-only and optional for control. Capture transitions immediately. Verify network load, free space, log retrieval and behavior with missing or full storage. Keep logging off the critical motion path. Provide Driver Station warnings when dashboard unavailable.

**OBS-03** Replay recorded pose and feedback through the same decision code using logged time and inputs. Compare mode, inhibits and requested velocities cycle by cycle. No hardware writes or live tunables. Replay checks application behavior, not Phoenix estimator reconstruction.

**OBS-07 • Drive decision replay.** Start at the first disabled drive evaluation with the same known initial drive state, configuration, stage limits and schema. Log the starting state once, including reference, selected profile, latches, timers and previous demand. Replay contiguous samples through the production drive decision and final gate using a no-write adapter. Supply recorded sequence, timestamps, raw controls, packet freshness, controller identity, mode, alliance, sensor and power observations, scheduler ownership and interruption events, command submission presence and time, and external IO results when originally observed.

Recompute button edges, profile selection, shaping, reference changes, timers, permission, stop reasons and final requests. Never feed back recorded answers or reload state each cycle. Missing starting state, incompatible inputs or a dropped cycle invalidates the comparison. No recreation of controller boot, WPILib scheduling or vendor estimation is required. Test actual bindings, scheduling, interruptions and dispatch separately under TEST-01.

**SIM-01 • First movement at M2.** Provide an interactive desktop-only forward and reverse drive using the real binding, default command, Drive safety gate and SIM adapter. Support controller port 0 and a documented keyboard alternative through the same input path. Use a simple time-stepped motion model with synthetic geometry and separate speed and position state. Advance position from simulated speed and elapsed time. Show a labeled robot marker in a visible Drive view, simulated speed, final request, mode and Ready or blocking reason. Keep the marker in view for both directions. Never map the stick directly to the graphic, bypass rearm, open hardware or feed truth pose to an estimator.

### The 2D Drive view

**SIM-03 • One desktop view from first movement through Practice.** Open a 2D Drive view alongside WPILib Sim GUI without requiring AdvantageScope, an Xbox controller or hardware. A separate window is fine. Let a student see where the robot is going, which way each tire points and why motion is allowed or blocked.

![Teleop enabled and Ready. The arrow points 31.6 degrees left of local +X while the nose points 19 degrees left. Four white stripes show tire alignment. The turn rate is 27.4 degrees per second with a limit of 36.0.](docs/drive-view.png)

*Simulated turn in Checkout.* The gold arrow shows **travel now, 31.6° left of local +X**. The triangle shows where the nose points, 19.0° left of +X. The driver started straight ahead and only recently added leftward input. Position shows the total displacement from the start, 0.39 m forward and 0.02 m left. Each white stripe shows how that tire lines up.

Teleop is enabled and the drive gate reports Ready. Compare the turn rate (+27.4°/s) with the Checkout limit (36.0°/s). This illustration includes later features. The style, keys, dimensions, mass and readings are examples. Never copy them into a real profile.

| First required | What the student sees | Check at that milestone |
|---|---|---|
| M2 | A labeled robot with a visible front on a scrolling grid with a distance scale. Show SIM, the coordinate frame (LOCAL until a field reference exists), enable state, Ready or the blocking reason, final request and simulated speed with units. Show the active keys and which window needs focus. | Run the TEST-01 first-drive checks. Drive far enough in both directions to scroll. Disable while moving. The request goes neutral immediately even if the marker coasts. |
| M3 | Animate all four tires independently at their simulated module locations. Show heading, turn rate, position, manual forward, speed profile and effective limits. Display turn rate and its limit in the same units. | Strafe, turn while translating, then stop and engage X-lock. Compare tire angles with simulated feedback in FL, FR, BL, BR order. Changing manual forward must leave the pose alone. |
| M4 | Show the active fault, affected corner when known, recovery action and available power observations with units. Label estimates and mark missing or stale data explicitly. | Use the M4 fault fixtures. Compare a lost power reading with a critical module fault. Check the displayed reason, final request and recovery against the gate. |
| M5 | Keep the 2D view alongside the SIM-02 physics and separate AdvantageScope 3D comparison. Draw the simulated truth pose and label it as truth. Leave the estimate comparison to AdvantageScope. | Repeat the first drive with AdvantageScope closed. Compare the view with the logged truth pose in the same frame. Complete the separate M5 acceptance checks under TEST-01. |

Render a consistent snapshot of simulated motion and control decisions. Keep physics, fault injection and drive permission outside the renderer. A keyboard input adapter must use the normal simulated controller path. The view must never write outputs or supply estimator inputs. From M3 onward verify the same scripted inputs produce the same drive decisions with rendering disabled. Hide future fields or mark them unavailable. Leave room for later mechanisms without creating absent ones.

M2 needs only the SIM-01 motion model. At M3 a simple time-stepped steering response and swerve kinematics suffice. Show simulated angles even when they differ from targets. Save detailed motor, mass, electrical and sensor modeling for M5.

### Simulation physics and estimation

**M5 physics.** Use Phoenix’s built-in swerve simulator for interactive driving. Advance `updateSimState` from one SIM time source with elapsed seconds and simulated supply voltage. SIM has its own labeled synthetic geometry and battery. Model steering response, wheel dynamics, chassis motion, encoder and gyro measurements, approximate current and voltage sag. Commands must not directly become measurements. Inject sensor dropout, stalls, disconnected controllers and bad configuration. Document model limitations.

**OBS-04** All application decisions read logged immutable snapshots, including actual time deltas, tunables, raw button levels, configuration and health. No live clock, asynchronous mutable state or vendor reads in replay decisions. Log observed values separately from requests. Over 5 minutes of representative load report loop median, p99, maximum, missed deadlines, CAN utilization, errors, storage growth and dropped samples. Initial DEV acceptance targets are p99 application execution below 20 ms, no consecutive overruns and no missing control samples with healthy storage. Repeat with simulated failed storage and disconnected viewers. Verify control remains responsive, issue one persistent warning and avoid blocking retries.

**SIM-02** Maintain independent physical ground truth. Integrate simulated wheel dynamics and sensor measurements before estimation. Never feed truth pose to the estimator. Change estimator wheel radius alone by +10% on a straight ideal run and verify approximate +10% distance error. Separately inject steering offset, gyro sign error, signal loss, slip and voltage sag. Compare reported estimate, truth and resulting requests.

**M5 visualization.** Phoenix assumes no wheel slip. For the ideal run, integrate simulated wheel motion with the physical model’s geometry before sensor errors. Keep this reference independent of estimator calibration. Apply slip to the simulated chassis motion in the fault test. A separate scripted fixture may exercise faults the built-in simulator cannot reproduce. Never substitute a copy of estimated pose for truth. Use one built-in AdvantageScope robot and a ghost on the 3D Field. No custom assets or additional physics engine required.

**OBS-05 • Evidence chain.** Record raw demand, shaped demand, permission and reason, dispatched request, vendor-reported targets, measured module states and estimated chassis response separately with validity and timestamps. Phoenix setControl returning void supplies no acceptance evidence. Report unavailable targets as unknown. Use structured events for timing. Tag logs with unique run ID, time when available, build, stack, profile revision, battery, stage and profile. Reproduce decisions from original profile and timestamps, reject incompatible replay schemas explicitly.

**OBS-06 • Storage.** Check board-specific [storage risks](https://github.com/wpilibsuite/SystemcoreTesting) and [logging limitations](https://github.com/wpilibsuite/SystemcoreTesting/blob/main/AdvantageKit.md) before choosing media. On affected early units avoid unreliable USB media. Do not depend on match metadata or delayed console output. Measure bytes/minute, estimate remaining minutes and verify retrieval across clean shutdown and restart. Test missing/full media using a controlled fixture without endangering existing logs.

## 7. Acceptance and build sequence

Use this table as the practical checklist. Apply PWR-06 where relevant. Record profile, build, operator and date once per session. For each stage record pass or hold, the result, next action and a link to supporting measurements or logs. Reuse existing evidence. A desktop pass never signs off physical motion. Numeric checkout targets are initial team review targets, not league rules.

| Stage | Test and evidence required to advance |
|---|---|
| A • Desktop | Clean build with incomplete DEV. Test silent reserved ports, misplaced devices, CAN 0 telemetry loss without drive lockout and drive feedback loss with drive inhibition. Repeat with a different drive port in a test profile. For each drive bus outage verify DRIVE_CAN_LOST names the correct port. Reject FD on S1 under Beta 1. Reject conflicting addresses, wrong profile, invalid geometry and missing offsets. Simulate combined motion, stop, disable, late alliance, invalid feedback, controller reconnect with held sticks and dashboard loss. Test all profile caps with diagonal input, rejected upgrades, held bumpers across enable, disabled reset and unchanged POV speed. Replay the same requests within documented numeric precision. |
| B • Disabled discovery | Before energizing inspect battery, main breaker, supply, wire and breaker sizing, accessible disconnect, termination and firmware against current rules and manuals. Verify physical port labels and termination at both ends of each populated bus against installed hardware documentation. Confirm CAN 0 sees the PDH and the selected drive bus sees all 13 listed devices. Investigate extras per SAFE-04. Verify the configured port and mode against the wiring record. Confirm vendor support and measure signal rates, bus load and timing margins with all 13 devices at the intended reporting rates before integrated motion. If any check fails, keep integrated motion inhibited. Discover one device at a time using supported vendor tools. Read sensors without constructing an incomplete drivetrain. |
| C • Module checkout | Secure chassis, clear wheels, assign one control owner. Verify applied hardware protection, independent cutoff and reviewed jog bounds before motion. Use supported vendor tools under supervision for individual motor checks. Align forward using vendor procedure, record offsets and verify after reboot. Check drive/steer signs and gyro mounting. Target settled steering error ≤3°. |
| C2 • Secured integrated fixture | End vendor control and verify exclusive application ownership, physical disable access, wheels clear and reviewed low-energy test bounds. Complete TEST-02 before floor motion. |
| D • Integrated checkout | Verify stop and rearm before floor tests. Use a clear area and spotter. Start at reduced demand, measure floor stopping distance and abort if bounds fail. At checkout limits test forward, left, CCW, diagonal, POV and Y reset. At 90° yaw verify field forward remains fixed. Exercise both alliance references in simulation. Confirm no motion in Auto/Test. |
| E • Characterize | Measure wheel radius, 3 m straight run and return after 360° turn. Initial targets ≤5% distance error and ≤3° heading error. Log steering response, acceleration, braking, supply sag, peak currents, bus utilization and thermal behavior. When changing radius or other operational settings, restore restricted limits under CFG-12, repeat affected fixture and Checkout tests, then verify distance using the final settings before advancing. Review before raising caps. |
| F • Practice | Repeat under normal limits with representative logging. Compare outputs with replay. Demonstrate driver diagnosis and rollback to the archived build. Record unresolved issues and obtain driver and mentor sign-off. |

**REL-01** Archive executable, configuration, dependency locks, clean/dirty Git state, image, firmware, logs and rollback procedure per robot. Rehearse restoring the last known good matching profile with robot disabled and verify identity before enable.

**TEST-01 • First drive.** At M2 run the [README exercise](README.md#first-successful-drive) and scripted tests through the same final adapter. Verify forward and reverse displacement, stop on release, immediate neutral on disable, held-input rejection and recovery. Confirm a forced veto prevents fresh acceleration despite nonzero input. Distinguish simulated coast from retained commands. Record platform, launch steps, input mapping, visible result and test evidence. Mark interactive verification pending if only automated tests ran.

**M5 acceptance.** Run the [3D drive exercise](README.md#drive-in-3d-at-m5) with no hardware. Show the two poses, four vectors, stick and POV directions after a quarter turn, disable and rearm. Open the saved log to verify playback. Show the SIM-02 radius error in a recorded comparison. Verify closing the viewer leaves control unchanged. Record the observed results or mark the interactive check pending. Log playback alone cannot satisfy OBS-07 decision replay.

**Production path through stage A.** Run the same controller bindings, default command, safety logic and final IO dispatch as deployment with fake IO. Demonstrate a valid DEV drive request reaches the adapter. Test incomplete and conflicting profiles, replacement invalidation, missing packaged data, wrong identity, harmless extras, single-corner loss and reboot. Select Normal, wait 500 disabled cycles, enable and verify persistence. Test DEV reset once, COMP retention, held and simultaneous bumpers, X-lock release with deflected sticks, precision release, POV precedence and heading reset. Test stale requests and missing diagnostics independently. Replay must match discrete decisions exactly and continuous application requests within 0.000001 SI units for the same logged samples. Test absent and stale approvals, invalid caps, rejected Full, fixture ceilings and restored old packages after replacement. Replay disabled selection through enable, interruption and rearm at accelerated speed without a live HID or wall clock. Detect a dropped cycle. Record unit, integration, simulation, replay and physical results separately.

**Setup cases for TEST-01.** Run Foundation with a blank DEV profile and no hardware questions. Use the same synthetic chassis for manual entry and a representative supported constants export. Compare geometry, device mapping, offsets, signs, units and requests. Include a valid zero and false. Reject a swapped corner against known mapping, ambiguous units, duplicate device address, stale calibration and unsupported bus. A partial import must preserve established values and identify gaps. Test wrong target, settings changed after approval, a cosmetic-only rebuild and a disconnected optional PDH. No case may silently raise limits.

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

For each new mechanism, identify shared feedback, collision clearances, stability limits and electrical dependencies. Define permitted overlap, enforced interlocks, safe holding or stopping and recovery. Apply these constraints to individual commands as well as sequences. Test both start orders, simultaneous starts, early completion, cancellation, timeout, a stalled mechanism and loss of required feedback. Check affected outputs and recovery while independent operations continue when safe. Include drive acceleration during operation under PWR-05/06. TEST-04 still governs autonomous authorization.

**First milestone** — A student can start from a clean checkout, explain a motion inhibit, drive the development chassis field-relative, measure odometry error, retrieve a log and replay the driver decisions. Competition readiness requires separate evidence on the competition build.

## 9. Review traceability

### v2.2 amendment for the 2D Drive view

A moving marker alone cannot show students why the tires turn before the chassis changes direction. SIM-03 replaces the former **Progression** paragraph after SIM-01 with the staged view and checks above. SIM-01, SIM-02, OBS-02 and TEST-01 retain their existing obligations. The picture is a teaching aid, never acceptance evidence.

**Adoption.** Keep the existing Drive view and extend it through the target milestone. Update the robot README and repeat each applicable [SIM-03 check](#the-2d-drive-view) plus the applicable TEST-01 checks. Record observed results separately from automated checks. Mark unobserved interactive checks pending. This amendment changes no motion permissions.

### v2.1 amendment for command organization and coordination

A project can follow the template yet interrupt manual driving when an operator prepares to score. SW-02 and SW-03 add organization and ownership checks. NEXT-02 now requires interaction tests as mechanisms arrive. These additions supersede no prior requirements and change no operating permissions.

| Changed ID | Acceptance and migration for existing projects |
|---|---|
| SW-02 | At M1 compare the actual package tree with the team conventions. Review deviations before expanding. Repeat the M2 reader trace after moves. |
| SW-03 | At M3 demonstrate both independent and conflicting commands with the real scheduler and simulated outputs. |
| NEXT-02 | On each extension, check the interaction cases above with PWR-04/05/06 and TEST-04. Foundation needs no additional mechanism. |

When adopting this revision, follow [the bundle migration procedure](docs/agent-prompts.md#4-apply-a-specification-change). Preserve working behavior, update diagrams and repeat affected checks.

### Historical review cases

The entries below map the 22 v1.5 final review scenarios to their primary v2.2 requirements. They track specification coverage only. Record implementation and hardware evidence separately.

| Review case | Concern | Primary requirement |
|---|---|---|
| A01 | Stop behavior | SAFE-07 |
| A02 | Fixture ownership | TEST-02 |
| A03 | Physical corner verification | TEST-02 |
| A04 | Heading recovery | DRV-10 |
| A05 | Stale inputs and resets | SAFE-03, SAFE-04, SAFE-08 |
| A06 | Target check | CFG-11 |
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
| C07 | Minimal setup | CFG-04 |
| C08 | Student and competition handoff | TEST-04 |
