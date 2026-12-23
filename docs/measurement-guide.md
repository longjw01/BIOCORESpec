# How to measure and configure the drivetrain

[Worksheet](drive-worksheet.md) · [Fillable PDF](drive-worksheet.pdf) · [Safety and commissioning](../2027-SystemCore-Foundation-v2.1.md#7-acceptance-and-build-sequence)

For desktop simulation you can leave every field blank. For hardware, print one sheet or save a filled copy in the robot project. Keep the original template in the pinned bundle unchanged. If you have generated constants for this exact chassis, give them to the programmer and fill only the gaps.

## 1. Measure the module locations

**Disconnect the battery and secure the chassis.** Identify the front with the drive team and mark it with tape. Stand behind the robot facing forward. Your left is robot left. Label all four corners before recording IDs.

```text
                  FRONT (+X)
                      ↑
       FL  ●──── track width ────●  FR
           │                     │
 LEFT (+Y) │          +          │  wheelbase
           │       center        │
       BL  ●─────────────────────●  BR
```

The dots are the vertical axes the modules turn around. Locate the center of each steering bearing using the module drawing or the CAD assembly. An axle, tire edge or frame rail can be offset from that center.

1. Measure FL to BL and FR to BR parallel to the robot's forward axis. This is the **wheelbase**.
2. Measure FL to FR and BL to BR across the robot. This is the **track width**.
3. Confirm the pairs agree, the rows line up and the center is halfway between opposing axes. Recheck any discrepancy before assuming symmetry. For a centered rectangle, record just two lengths and one unit.
4. For an irregular layout, mark the chosen drivetrain origin in CAD or on the chassis. Measure the signed forward and left displacements to each axis separately. Record all eight coordinates in the same units. Do not use diagonal distances.

**Example only.** A centered 24 in wheelbase and 22 in track give FL (+12, +11) in and BR (−12, −11) in. Multiply inches by 0.0254 or divide millimeters by 1,000 for meters. For centered rectangles compare imported positions with half the measured spacings. For other layouts compare each signed position from the chosen origin. Never halve a corner coordinate twice.

Check the module label, installed gear option and wheel against [the design](../2027-SystemCore-Foundation-v2.1.md#3-hardware-and-starting-settings). The nominal wheel radius is half the outside tread diameter. Use the design value if confirmed. Effective rolling radius comes later at stage E.

## 2. Match devices to corners

With power isolated, trace the wiring and labels. The drive motor spins the wheel. The steer motor turns the module. The CANcoder senses steering angle. A CAN ID is a device address, separate from the power channel number.

Only after the team's electrical inspection, follow stage B for disabled discovery. Use the supported tools for the installed releases. Cross-check one device at a time with its physical label or supported identify light. Never assign corners by discovery order. Resolve duplicate or unexpected devices before proceeding. Use the REV-supported tool or wiring record to identify the PDH, then verify on CAN 0. Missing PDH telemetry alone does not stop healthy drive.

Read the Pigeon model from the housing. Sketch the marked sensor axes relative to robot front, left and up. Use the matching vendor mounting guide or configuration tool to obtain **mount yaw, pitch and roll in degrees**. Record the mounting correction, never a live heading reading. Enter zeros only for confirmed alignment. Have the team verify heading sign and orientation during supervised checkout.

## 3. Collect calibration results

**Stage C requires a mentor, a secured chassis with wheels clear, verified protection, one control owner, an independent cutoff and reviewed limits for jog voltage, current, duration and abort conditions.** Stop if the setup or tool support is uncertain. Keep hands clear during powered checks. Isolate power before touching the mechanism. Never run a vendor control test alongside robot control.

Limit C to supervised individual vendor checks. If a vendor test moves multiple modules together, defer it until separately reviewed under secured fixture limits. Reserve integrated robot application tests for C2 after verified readback and exclusive application control.

Where supported, follow CTRE's [project setup](https://v6.docs.ctr-electronics.com/en/stable/docs/tuner/tuner-swerve/creating-your-project.html), [module calibration](https://v6.docs.ctr-electronics.com/en/stable/docs/tuner/tuner-swerve/configuring-your-modules.html) and [drivetrain validation](https://v6.docs.ctr-electronics.com/en/stable/docs/tuner/tuner-swerve/validating-drivetrain.html). Verify support for this SystemCore release first. Otherwise use the installed vendor's supported calibration procedure.

- Align the module to the manufacturer's forward reference. A wheel can look straight while facing 180° backward. Check the gear side or alignment marks.
- Save the **configured** signed offset in turns and the encoder direction. Keep the raw alignment reading separately in the commissioning notes. A raw angle is not necessarily the configured offset. Divide degrees by 360 only when the convention and sign match.
- Record drive and steer inversion in the same convention as the output code. Never guess based on a mirrored module. Confirm forward, quarter-turn sign and persistence after restart under TEST-02.
- Save the generated constants, tool version and calibration date with the chassis record. If the export omits a setting, check the effective configuration. Never fill a gap from a different robot.

## 4. Check the import

The programmer can map a supported export such as `TunerConstants.java` once in VS Code. No student needs to run an importer. In the robot project, give the coding agent the file and the worksheet or only the missing entries. Keep the original export outside compiled source folders.

| Compare | What to verify |
|---|---|
| Location and identity | Match each named corner to its signed position, drive, steer and encoder. Check the native bus, Pigeon and all addresses against the physical mapping. |
| Units and calibration | Resolve named units and shared constants. Check turns versus radians, inversion meanings, wheel radius versus diameter and gearing conventions. Apply each offset in exactly one layer. |
| Compatibility | Check model, controller type, firmware, feedback and license. Keep team protection and speed settings. Resolve conflicts before using affected outputs. |
| Result | Review a short list of changed values and unresolved items. Confirm on hardware in B, C and C2. A successful import alone verifies nothing physical. |

## 5. Finish checkout with the team

Follow [stages A–F](../2027-SystemCore-Foundation-v2.1.md#7-acceptance-and-build-sequence) in order, including C2 before floor tests. At stage E, compare a straight measured run with wheel rotation. Effective radius in meters equals travel in meters divided by wheel rotation in radians after gearing and coupling correction. Repeat and investigate slip. Recheck affected tests after changes. Leave mass, inertia, frame dimensions and detailed power-channel mapping until a feature needs them.
