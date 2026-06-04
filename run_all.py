"""
run_all.py
==========
Master script — runs the full data science pipeline in order.
Run: python run_all.py
"""

import subprocess, sys, time

STEPS = [
    ("Generating Dataset",         ["python", "data/generate_data.py"]),
    ("Exploratory Data Analysis",  ["python", "notebooks/01_exploratory_data_analysis.py"]),
    ("Sales Prediction (ML)",      ["python", "notebooks/02_sales_prediction.py"]),
    ("Customer Segmentation (RFM)",["python", "notebooks/03_customer_segmentation.py"]),
]

print("=" * 60)
print("  RETAIL SALES — END-TO-END DATA SCIENCE PIPELINE")
print("=" * 60)

for step_name, cmd in STEPS:
    print(f"\n▶  {step_name} ...")
    t0 = time.time()
    result = subprocess.run(cmd, capture_output=False, text=True)
    elapsed = time.time() - t0
    if result.returncode == 0:
        print(f"   ✅  Done in {elapsed:.1f}s")
    else:
        print(f"   ❌  Failed (exit code {result.returncode})")
        sys.exit(1)

print("\n" + "=" * 60)
print("  ALL STEPS COMPLETE — check the outputs/ folder")
print("=" * 60)
