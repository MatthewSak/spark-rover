# Spark | ESP32 camera rover for 3D scene capture

[Engineering report](docs/engineering-report.pdf) · [LaTeX source](docs/engineering-report.tex) · [Mechanical CAD and print files](cad/README.md) · [Verify the print meshes](cad/README.md#check-the-stl-exports) · [3D viewer meshes](media/README.md) · [Full case study](https://matthewsakhno.com/spark-robotic-rover-3d-memories/) · [Team repository](https://github.com/sai3000pro/spark) · [Portfolio](https://github.com/MatthewSak/engineering-portfolio)

![The assembled Spark rover with a phone mounted above the chassis](https://matthewsakhno.com/portfolio-assets/spark-rover-hero.webp)

*The rover carried the phone through a scene so the team could record the same surfaces from several angles.*

| | |
|---|---|
| **My role** | Rover lead · mechanical design, fabrication, electronics, and ESP32 controls |
| **Build** | Roughly one day for the rover · two 540 brushed motors · MG995 steering servo |
| **Result** | 1st in the SummerHacks 2026 Main Track · 2nd in the TECHNATION Data Intelligence Track |

## What I built

Spark needed overlapping phone footage for 3D reconstruction. I designed a steerable chassis with off-the-shelf RC wheels and printed hubs. The front hubs spun freely during steering, and the rear hubs transferred motor torque. I adjusted the steering pivot geometry and servo position during assembly to keep the linkage moving freely.

I integrated the motor controller, power wiring, and servo around an ESP32. I checked steering travel and drive direction separately before mounting the phone. [Published rover firmware](https://github.com/sai3000pro/spark/tree/main/firmware)

## How the rover drives and steers

```mermaid
flowchart TD
    command["Manual or follow commands over Wi-Fi"] --> esp["ESP32 command handling and watchdog"]
    esp -->|Throttle PWM| esc["Electronic speed controller"]
    esp -->|Steering PWM| servo["MG995 steering servo"]
    esc --> motor["Two 540 brushed drive motors"]
    servo --> wheels["Front-wheel steering linkage"]
```

Separate 50 Hz PWM signals control propulsion and steering. The published person-follower firmware ramps throttle in follow mode and constrains steering to its configured travel. When commands stop, the watchdog sets drive to neutral and recenters the steering.

| Firmware setting | Configured value |
|---|---:|
| Drive neutral and steering center | 1,500 µs pulse on each output |
| Manual command timeout | 5 s |
| Follow command timeout | 800 ms |

[Firmware settings](https://github.com/sai3000pro/spark/blob/989e3c5cf5308ea6e168d8eda3b3bfbc7a415dc5/firmware/esp32_person_follower/ESP32_Person_Follower.ino#L32-L65) · [Watchdog implementation](https://github.com/sai3000pro/spark/blob/989e3c5cf5308ea6e168d8eda3b3bfbc7a415dc5/firmware/esp32_person_follower/ESP32_Person_Follower.ino#L324-L339)

![Published Spark CAD views of the chassis, servo cradle, front hub, and rear hub](media/spark-cad-components.webp)

*The mounts and hubs were designed around the off-the-shelf motors, wheels, and steering servo.*

## What we demonstrated

The team showed the assembled rover alongside an interactive 3D reconstruction. The phone footage fed the team's capture and reconstruction tools. The published indoor Gaussian-splat example used 1,321 frames and around 749,000 splats. Jack Le led reconstruction and core software, Saivenkat Jilla worked on detection and the front end, and Aman Shah designed the product flow and interface. [Team submission and demo](https://devpost.com/software/spark-350yoq) · [TECHNATION event recap](https://technationcanada.ca/en/news/build-under-open-skies-technations-summerhacks-2026/)

## Reproduce the CAD checks

The [mechanical build guide](cad/README.md) covers the original 11 STL exports, the print quantities and assembly order. The [OpenSCAD chassis reference](cad/REFERENCE_chassis_dimensions.scad) records the hole and slot layout. From the repository root, run `python3 cad/check_meshes.py` to repeat the mesh edge checks. The [original validation report](cad/STL_VALIDATION.txt) records dimensions, connected bodies and winding.

- [Engineering report and design checks](docs/engineering-report.pdf) · [LaTeX source](docs/engineering-report.tex)
- [Project media and mechanical viewer files](media/README.md)
- [Team ESP32 sketches for drive and odometry](https://github.com/sai3000pro/spark/tree/989e3c5cf5308ea6e168d8eda3b3bfbc7a415dc5/firmware)
