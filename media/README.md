# Published Spark mechanical meshes

These files preserve all four printed-part meshes published in Matthew Sakhno’s Spark case study. The chassis holds the 540-motor brackets, the cradle supports the steering servo, the front hub spins freely on its axle, and the rear hub transfers drive torque. Matthew designed and fabricated these rover components. [Interactive views and build notes](https://matthewsakhno.com/spark-robotic-rover-3d-memories/)

| File | Version | Vertices | Triangles | Published source |
|---|---:|---:|---:|---|
| [Chassis](spark-model-chassis-clean-v6.sparkmesh) | 1 | 10,744 | 10,828 | [Chassis mesh](https://matthewsakhno.com/portfolio-assets/spark-model-chassis-clean-v6.sparkmesh) |
| [Servo cradle](spark-model-servo-cradle-clean-v6.sparkmesh) | 1 | 186,940 | 343,480 | [Servo cradle mesh](https://matthewsakhno.com/portfolio-assets/spark-model-servo-cradle-clean-v6.sparkmesh) |
| [Front hub](spark-model-front-hub-clean-v6.sparkmesh) | 1 | 35,199 | 60,368 | [Front hub mesh](https://matthewsakhno.com/portfolio-assets/spark-model-front-hub-clean-v6.sparkmesh) |
| [Rear hub](spark-model-rear-hub-clean-v6.sparkmesh) | 1 | 84,724 | 150,116 | [Rear hub mesh](https://matthewsakhno.com/portfolio-assets/spark-model-rear-hub-clean-v6.sparkmesh) |

The [four-part render](spark-cad-components.webp) is the published still for the same mechanical parts. [Original render](https://matthewsakhno.com/portfolio-assets/spark-cad-components.webp)

Each mesh uses the website viewer’s binary display format. The header begins with `SPKM` and contains the format version, vertex count, and index count as little-endian 32-bit values. The payload holds float32 position and normal arrays followed by 32-bit triangle indices. Each mesh has its own display scale. Assembly dimensions and tolerances require the original manufacturing model. [Case study and browser viewer](https://matthewsakhno.com/spark-robotic-rover-3d-memories/)
