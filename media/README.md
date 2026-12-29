# Published Spark mechanical meshes

These files preserve two of Matthew Sakhno’s printed-part views from the Spark case study. The chassis presents the 540-motor bracket mounting pattern. The front hub presents the freewheel axle and wheel interface. Both parts come from the rover geometry Matthew designed and printed. [Interactive views and build notes](https://matthewsakhno.com/spark-robotic-rover-3d-memories/)

| File | Version | Vertices | Triangles |
|---|---:|---:|---:|
| [Chassis](spark-model-chassis-clean-v6.sparkmesh) | 1 | 10,744 | 10,828 |
| [Front hub](spark-model-front-hub-clean-v6.sparkmesh) | 1 | 35,199 | 60,368 |

Each mesh uses the website viewer’s binary display format. The header begins with `SPKM` and contains the format version, vertex count, and index count as little-endian 32-bit values. The payload holds float32 position and normal arrays followed by 32-bit triangle indices. Each online view uses its own display scale. The full case study also shows the servo cradle and rear hub. [Case study and browser viewer](https://matthewsakhno.com/spark-robotic-rover-3d-memories/)
