# Power BI Dashboard

The repository contains `dashboard_prototype.html`, a self-contained visual reference matching the supplied dashboard style. Open it in a browser for layout/content review. It is not a .pbix or a claim of a verified Power BI Desktop report.

No `.pbix` is claimed or generated. Power BI Desktop is required for manual dashboard creation and verification.

## Import

1. Open Power BI Desktop.
2. Get Data > Text/CSV.
3. Import `powerbi/public_student_data.csv` and `powerbi/synthetic_attendance_data.csv`.
4. Keep public and synthetic tables separate. The public UCI records do not have student IDs or attendance; the synthetic attendance table must remain labeled Synthetic.

## Model

Do not create an arbitrary relationship between the public and synthetic tables unless a shared synthetic key is deliberately modeled. In this project, no supported public/synthetic record match exists. If a relationship is not needed, leave the tables unconnected.

## Recommended visuals

- KPI cards: Total Public Students, Average Public Marks, Public Pass Percentage, Public Fail Percentage, Average Attendance.
- Subject/period averages: clustered column chart using G1, G2, G3 averages.
- Grade distribution: add a calculated demonstration grade column or use G3 bands.
- Performance distribution: histogram or column chart using average marks.
- Attendance: histogram or clustered chart using synthetic attendance.
- Support: table for public G3 <10 and synthetic G3 <10 or attendance <75%.
- Filters/slicers: grade (calculated), academic period (available only in each source), class/group (if present).

## Layout and formatting

Use a 16:9 page, a dark blue title band, neutral white canvas, consistent KPI card colors, and 12-16 pt readable labels. Use tooltips and titles to clearly label public versus synthetic sources.
