# Excel Formula Guide

The workbook uses formulas for overall student marks and pass status:

- Overall marks: `=AVERAGE(G1:G3)` adapted to each student row.
- Pass status: `=IF(OverallMarks>=10,"Pass","Fail")`.
- Dashboard total: `=COUNTA(StudentDataIDs)`.
- Average: `=IFERROR(AVERAGE(OverallMarksRange),0)`.
- Pass percentage: `=COUNTIF(PassStatusRange,"Pass")/COUNTA(IDRange)*100`.
- Fail percentage: `=COUNTIF(PassStatusRange,"Fail")/COUNTA(IDRange)*100`.

These formulas use demonstration rules documented in the project. openpyxl writes formulas but does not calculate Excel cached values.
