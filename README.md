# 📊 Academic Performance Dashboard — Python Visualization

## What it does
A **4-panel data visualization dashboard** that plots semester-wise CGPA trends
and subject-wise performance using `matplotlib` and `pandas`.
## Dashboard Preview

![Academic Dashboard](krishna_gupta_academic_dashboard.png)

## Panels
| Panel | Chart Type | Shows |
|-------|-----------|-------|
| Top-left | Line + Area | CGPA improvement over semesters |
| Top-right | Bar Chart | Per-semester CGPA comparison |
| Bottom-left | Radar/Spider | Subject-wise marks in latest semester |
| Bottom-right | Table | Summary with Δ change column |

## How to Run
```bash
# 1. Install dependencies (one-time)
pip install matplotlib pandas numpy

# 2. Run
python cgpa_visualizer.py
```
The script opens an interactive window AND saves `academic_dashboard.png`.

## Customization
Edit the `data` dict at the top of the file:
```python
"CGPA": [6.95, 7.1, 7.65, 7.93, 8.9, 9.2],   # ← actual CGPAs
"Marks": [88, 72, 92, 98, 90, 86],           # ←  latest sem marks
```

