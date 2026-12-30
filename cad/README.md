# Spark rover mechanical CAD

This is Matthew Sakhno’s pivot-steering design package for the Spark camera rover. It includes the original STL exports, an OpenSCAD chassis dimensions reference, assembly previews and the original STL validation report. See the [rover case study](https://matthewsakhno.com/spark-robotic-rover-3d-memories/) for the photographed build.

![Steering assembly showing the central pivot, servo linkage and front axle beam](PREVIEW_STEERING_ASSEMBLY.png)

[Top view](PREVIEW_TOP_VIEW.png) · [OpenSCAD chassis dimensions reference](REFERENCE_chassis_dimensions.scad) · [Original mesh checks](STL_VALIDATION.txt)

## Mechanical design

The 215 × 138 × 5 mm chassis holds two rear 540 brushed motors in off-the-shelf steel brackets. The entire front axle beam rotates around an M6 pivot so one standard positional steering servo can turn both front wheels. The front hubs spin freely on M4 axle bolts. The rear hubs are clamped to 5 mm steel sleeves on the motor shafts and transfer torque to wheels with 12 mm hex sockets.

The OpenSCAD file documents the chassis outline and key hole and slot locations. The STL exports preserve the part geometry for this revision. The previews illustrate this CAD revision and the photos in the case study show the assembled prototype.

## Print files

| Position | File | Quantity |
| --- | --- | --- |
| Chassis | [Chassis for the two steel brackets](01_CHASSIS_for_purchased_540_brackets.stl) | 1 |
| Steering | [Standard servo cradle](02_STANDARD_SERVO_zip_tie_cradle.stl) | 1 |
| Steering | [Pivoting front axle beam](03_PIVOTING_FRONT_AXLE_no_bearings.stl) | 1 |
| Front wheels | [Freewheel hubs, two-up plate](04B_FRONT_HUBS_print_plate_2x.stl) or [individual hub](04_FRONT_12mm_hex_to_M4_freewheel_hub_PRINT_2.stl) | 2 hubs |
| Pivot | [M6 thrust washers, two-up plate](05B_M6_WASHERS_print_plate_2x.stl) or [individual washer](05_M6_PIVOT_thrust_washer_PRINT_2.stl) | 2 washers |
| Steering | [Optional servo-to-beam link](06_OPTIONAL_servo_to_beam_link.stl) | 1 if using the printed link |
| Phone mount | [Phone holder](07_UNIVERSAL_PHONE_HOLDER.stl) | 1 |
| Rear wheels | [Drive hubs, two-up plate](08B_REAR_HUBS_print_plate_2x.stl) or [individual hub](08_REAR_5mm_sleeve_to_12mm_hex_hub_PRINT_2.stl) | 2 hubs |

Use millimetres. Choose the two-up plate or the single-part file for each pair. The original build notes used PETG as the starting material for the chassis and called for denser infill on the beam and hubs. Review fit, fastener engagement and part strength on your own print before applying motor power.

## Check the STL exports

From the repository root, run the checker with Python 3. It uses only the standard library.

```sh
python3 cad/check_meshes.py
```

The [checker](check_meshes.py) reads all 11 original binary STL files and verifies that every triangle edge has exactly one oppositely directed mate. The [original validation report](STL_VALIDATION.txt) also lists bounding dimensions and the number of bodies per file. Use the assembly notes below to check fit on the actual hardware.

## Assembly notes

1. Attach the steel brackets and point both motor shafts outward. Fit the 3.17-to-5 mm steel sleeves and secure each rear printed hub with two opposed M3 set screws. The rear wheels use a hex drive and an M4 retaining screw with a large washer.
2. Secure a standard positional servo to the front cradle. Stack the two thrust washers around the front beam on the M6 bolt and adjust the nut until the beam pivots freely with little vertical play.
3. Ream the front axle holes for the partially threaded M4 axle bolts. Fit the wheels with the freewheel hubs and leave a little side play so they spin freely.
4. Centre the servo before installing the horn and linkage. Check left and right travel with the rover supported off the ground. Fit and strap the phone in after the drive and steering checks.

The original mesh report covers solid geometry. Matthew checked steering travel and drive direction on the assembled rover. See the [engineering report](../docs/engineering-report.pdf) for what was demonstrated.

## Firmware and attribution

Matthew designed and fabricated the rover hardware and integrated the ESP32 drive electronics. The wider Spark team built the capture and reconstruction workflow. The team's existing source includes [person-following drive and steering](https://github.com/sai3000pro/spark/tree/main/firmware/esp32_person_follower) and a separate [odometry sketch](https://github.com/sai3000pro/spark/tree/main/firmware/esp32_odometry).
