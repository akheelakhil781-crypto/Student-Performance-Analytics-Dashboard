# DAX Measures

Use a `PublicStudentData` table with `G1`, `G2`, `G3`, and `public_record_id`, and a separate `SyntheticAttendanceData` table.

```DAX
Total Public Students = DISTINCTCOUNT(PublicStudentData[public_record_id])

Average Public Marks =
AVERAGEX(
    PublicStudentData,
    DIVIDE(PublicStudentData[G1] + PublicStudentData[G2] + PublicStudentData[G3], 3)
)

Pass Mark = 10

Public Pass Count =
COUNTX(
    PublicStudentData,
    IF(AVERAGE(PublicStudentData[G1], PublicStudentData[G2], PublicStudentData[G3]) >= [Pass Mark], 1)
)
```

The `AVERAGE(G1,G2,G3)` expression is not valid DAX; use `AVERAGEX` as above for each record. Pass count:

```DAX
Public Pass Count =
COUNTX(
    PublicStudentData,
    VAR StudentAverage =
        DIVIDE(PublicStudentData[G1] + PublicStudentData[G2] + PublicStudentData[G3], 3)
    RETURN IF(StudentAverage >= [Pass Mark], 1)
)

Public Pass Percentage =
DIVIDE([Public Pass Count], [Total Public Students]) * 100

Public Fail Percentage =
DIVIDE([Total Public Students] - [Public Pass Count], [Total Public Students]) * 100

Highest Public Marks =
MAXX(PublicStudentData, DIVIDE(PublicStudentData[G1] + PublicStudentData[G2] + PublicStudentData[G3], 3))

Lowest Public Marks =
MINX(PublicStudentData, DIVIDE(PublicStudentData[G1] + PublicStudentData[G2] + PublicStudentData[G3], 3))

Average Attendance =
AVERAGE(SyntheticAttendanceData[attendance_percentage])

Low Attendance Students =
CALCULATE(
    COUNTROWS(SyntheticAttendanceData),
    SyntheticAttendanceData[attendance_percentage] < 75
)
```
