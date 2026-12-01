# Healthcare Operations Intelligence
Interactive dashboard for patient visits, waiting times, admissions, length of stay and bed occupancy.

## Run (Windows PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```
Dataset: 2,200 synthetic visits; no real patient information. This is a portfolio demonstration, not a clinical decision-support system or real hospital performance report.

Power BI DAX:
```DAX
Patient Visits = DISTINCTCOUNT(Visits[Visit_ID])
Average Wait Minutes = AVERAGE(Visits[Wait_Time_Minutes])
Admission Count = CALCULATE([Patient Visits],Visits[Outcome]="Admitted")
Admission Rate = DIVIDE([Admission Count],[Patient Visits])
Average Length of Stay = AVERAGE(Visits[Length_of_Stay_Days])
Average Bed Occupancy = AVERAGE(Visits[Bed_Occupancy_Pct])
Critical Visits = CALCULATE([Patient Visits],Visits[Triage_Level]="Critical")
```
