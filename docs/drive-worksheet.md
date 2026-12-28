# Drivetrain worksheet

[Fillable PDF](drive-worksheet.pdf) · [How to measure and calibrate](measurement-guide.md) · [Commissioning requirements](../2027-SystemCore-Foundation-v2.2.md#7-acceptance-and-build-sequence)

**Skip this for simulation.** Work on a copy in the robot project, outside the pinned design. Use one format. A matching Tuner X export can replace entries it supplies. Leave unknowns blank. Enter actual zeros explicitly.

Robot label / date ____________________   Constants file or calibration reference ____________________

## 1. With power isolated

Mark the front and label corners from the robot's perspective. Measure between steering axes. Use one unit throughout.

| Units (in or mm) | Wheelbase, front to back | Track width, left to right |
|---|---|---|
| | | |

For an asymmetric chassis, use the X and Y columns below instead. X points forward and Y left. For a centered rectangle leave X and Y blank.

| Corner | X | Y | Drive ID | Steer ID | CANcoder ID |
|---|---|---|---|---|---|
| FL · front left | | | | | |
| FR · front right | | | | | |
| BL · back left | | | | | |
| BR · back right | | | | | |

## 2. Confirm assignments at disabled discovery

DEV starts with all four modules and the Pigeon on native CAN 2 (S2) in classic mode. The REV PDH uses CAN 0. If the plan changes, update the wiring record and profile together before verification.

| Pigeon model | Pigeon ID | Mount yaw ° | Pitch ° | Roll ° | PDH ID |
|---|---|---|---|---|---|
| | | | | | |

## 3. Use calibration results from this robot

Use the signed configured offset in turns. Record direction and inversion exactly as named by the selected library. Attach the export if available.

| Corner | Offset (turns) | Encoder direction | Drive inverted | Steer inverted |
|---|---|---|---|---|
| FL | | | | |
| FR | | | | |
| BL | | | | |
| BR | | | | |

Changes from the planned modules, ratios, wheels or wiring __________________________________

Return the worksheet or export to the programmer. Review the mapped values before use. This sheet grants no permission to energize or move the robot.
