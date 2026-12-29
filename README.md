# Spark | Camera rover for 3D scene capture

[Portfolio](https://github.com/MatthewSak/engineering-portfolio) · [Full case study](https://matthewsakhno.com/spark-robotic-rover-3d-memories/) · [Team repository](https://github.com/sai3000pro/spark)

![The assembled Spark rover with a phone mounted above the chassis](https://matthewsakhno.com/portfolio-assets/spark-rover-hero.webp)

*The rover carried the phone through a scene so the team could record the same surfaces from several angles.*

| | |
|---|---|
| **My role** | Rover lead · mechanical design, fabrication, electronics, and ESP32 controls |
| **Build** | Roughly one day for the rover · two 540 brushed motors · MG995 steering servo |
| **Result** | 1st in the SummerHacks 2026 Main Track · 2nd in the TECHNATION Data Intelligence Track |

## What I built

Spark needed overlapping phone footage for 3D reconstruction. I designed a steerable chassis with off-the-shelf RC wheels and printed hubs. The front hubs spun freely during steering, and the rear hubs transferred motor torque. I adjusted the steering pivot geometry and servo position during assembly to keep the linkage moving freely.

I integrated the motor controller, power wiring, and servo around an ESP32. I checked steering travel and drive direction separately before mounting the phone. One firmware variant ramped throttle changes, constrained the steering pulse to the available travel, and returned drive to neutral after a command timeout. [Published rover firmware](https://github.com/sai3000pro/spark/tree/main/firmware)

## What we demonstrated

The team showed the assembled rover alongside an interactive 3D reconstruction. The phone footage fed the team's capture and reconstruction tools. Jack Le led reconstruction and core software, Saivenkat Jilla worked on detection and the front end, and Aman Shah designed the product flow and interface. [Team submission and demo](https://devpost.com/software/spark-350yoq) · [TECHNATION event recap](https://technationcanada.ca/en/news/build-under-open-skies-technations-summerhacks-2026/)

## Engineering report and project files

[Engineering report (PDF)](docs/engineering-report.pdf) · [Report source (Markdown)](docs/engineering-report.md)

- [Original project media and mechanical viewer files](media/README.md)
