# How the robot drives

Each of our four swerve modules has one motor to turn the wheel and one to drive it. The robot can slide sideways, spin in place or do both together.

## First drive at M2

Follow [First successful drive](../README.md#first-successful-drive) after M2 is built. You can move forward and backward, see a marker move and test what happens when you disable. This simple model cannot predict physical stopping distance.

### Read the 2D Drive view

Open the [illustrated Drive view](../2027-SystemCore-Foundation-v2.2.md#the-2d-drive-view). The grid shows distance. The triangle points toward the front of the robot. The request tells you what Drive asked for. Simulated speed tells you how fast the model is moving. Watch those numbers separately when you disable.

## Try turning after Foundation

Use this exercise once M3–M4 controls and simulated heading are available. M5 adds the full physics and replay checks. Watch the tire stripes in the Drive view when you strafe or turn. They show which way each wheel lines up.

1. Choose Checkout. Enable teleop with the sticks centered and the controls released. Healthy, fresh neutral input must last at least a quarter second before the robot will accept a new move.
2. Push the left stick forward. The robot builds speed toward the Checkout limit. Use the right stick to turn while still pushing forward. The robot keeps moving in the same direction across the floor as its nose turns.
3. Let go. The wheels slow down and hold their last direction. Wait for the robot to stop. Tap Y to make the direction the nose points your new forward. This leaves the robot’s estimated position and heading alone.
4. Hold D-pad up. Now the robot moves slowly toward its nose, even after a turn. Down means reverse. Release the D-pad and both motors on each module go neutral immediately. Let the controls rest again before moving. The robot can still coast.

## What else can the driver do?

| Control | What to expect |
|---|---|
| Left trigger | Slower, more precise stick movements. D-pad speed stays the same. |
| Hold X | Stop driving, then angle the wheels into an X to resist a push. Release and let the controls rest before driving again. |
| Right or left bumper while disabled | After a neutral pause, tap one bumper to move up or down one approved speed setting. Check the displayed speed before enabling. Full stays locked. |

## Follow a request through the code

About every 20 milliseconds the program reads the controller and sensors. A command asks Drive to move. Drive checks who owns the request, how old it is and whether movement is safe. Only then does it send a request to the motor controllers. The next sensor readings tell us what actually happened.

If a controller disconnects, the robot must stop requesting motion. Reconnecting with the stick held cannot restart it. Check the first blocking reason on the Driver Station. In the log, compare what the driver asked for, what Drive allowed and what the wheels measured. A zero request alone cannot prove a physical stop.

Read [the specification](../2027-SystemCore-Foundation-v2.2.md) for exact controls and fault recovery. Real driving requires the team’s commissioning checks in section 7.
