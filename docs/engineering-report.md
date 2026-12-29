# Spark rover engineering report

Matthew Sakhno designed and fabricated the rover, integrated the steering and drive electronics, and wrote the ESP32 controls. The hardware was one part of a team system that captured overlapping camera views, reconstructed a scene, and displayed it in a browser. Jack Le led reconstruction and core software, Saivenkat Jilla worked on detection and the front end, and Aman Shah designed the product flow and interface. The team built Spark during SummerHacks 2026. [Published build log](https://matthewsakhno.com/spark-robotic-rover-3d-memories/) · [Team submission](https://devpost.com/software/spark-350yoq)

## Design problem

The camera needed a controllable path through a scene so successive frames showed the same surfaces from overlapping viewpoints. The rover carried a phone and provided the steering and drive needed to collect those views. The build had roughly one day and a rover budget of about $150. I started with standard RC wheels and two 540 brushed motors, then designed the interfaces between those parts. [Hardware design notes](https://matthewsakhno.com/spark-robotic-rover-3d-memories/)

## Mechanical interfaces

| Interface | Design decision | Assembly check |
|---|---|---|
| Front wheel hubs | Free-spinning axles on the steered wheels, using the same wheel hex as the rear | Check that the front wheels spin freely and the linkage moves through the steering sweep |
| Rear wheel hubs | Drive sleeves transfer motor torque into the wheel hex | Verify the drive direction before attaching the camera payload |
| Servo and steering pivots | Repositioned the MG995 servo and adjusted pivot geometry and wheel spacing during assembly | Exercise the servo separately to check clearance and avoid linkage binding |
| Chassis and phone mount | Printed chassis and brackets support the drive hardware and upright phone | Check steering and propulsion before mounting the phone |

I modeled the parts in Onshape and iterated on fit and steering during the build. The nearby Toronto Public Library let me print revised interfaces during the event. The [chassis and front-hub meshes](../media/) are the published visual models from that build. Each view uses its own display scale. [Build photos and interactive models](https://matthewsakhno.com/spark-robotic-rover-3d-memories/)

## Control and capture

The ESP32 generates separate throttle and steering signals. The throttle signal feeds the electronic speed controller for the brushed drive motors. The steering signal controls the MG995 servo. Exercising each signal independently made it possible to sort a mechanical clearance issue from a propulsion or direction issue. In the published firmware, one variant ramps throttle, limits the steering pulse to the available travel, and returns drive to neutral after a command timeout. [Rover control write-up](https://matthewsakhno.com/spark-robotic-rover-3d-memories/) · [Firmware in the team repository](https://github.com/sai3000pro/spark/tree/main/firmware)

The phone recorded video, camera poses and lens calibration, plus depth on supported devices. The capture pipeline matched overlapping frames to recover camera viewpoints, then used those views to train a Gaussian splat. The published indoor example used 1,321 frames and roughly 749,000 splats. The indoor reconstruction and outdoor capture image came from separate scenes. [Capture and reconstruction notes](https://matthewsakhno.com/spark-robotic-rover-3d-memories/)

## Evidence and follow-up checks

- **Hardware bring-up.** I exercised steering and propulsion separately, checked travel and drive direction, and mounted the phone after those checks.
- **Joint demonstration.** At judging, we showed the assembled camera rover alongside the browser reconstruction. Spark placed first in the Main Track and second in TECHNATION’s Data Intelligence Track.
- **Proposed comparison.** Capture repeated runs over the same route with and without rover motion estimates. Keep the route and capture settings fixed, then compare registered frames and reconstruction coverage before attributing a difference to odometry.

[Build and demonstration notes](https://matthewsakhno.com/spark-robotic-rover-3d-memories/) · [TECHNATION recap](https://technationcanada.ca/en/news/build-under-open-skies-technations-summerhacks-2026/)

## Project materials

The local meshes document Matthew’s mechanical contribution. Source for the capture, reconstruction, browser tools, and rover firmware lives in the team repository. Consult that upstream project before redistributing team files. [Team repository](https://github.com/sai3000pro/spark)
