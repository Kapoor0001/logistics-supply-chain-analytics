
import os
import numpy as np
import pandas as pd

# Set random seed for consistent results
np.random.seed(42)
num_records = 12000

print("Step 1: Generating Raw Logistics Dataset with Data Anomalies...")

# Generate shipment identifiers and route details
shipment_ids = [f"SHP{100000 + i}" for i in range(num_records)]
origins = np.random.choice(
    ["Gurugram", "Delhi", "Mumbai", "Bengaluru", "GURUGRAM", "delhi", "mumbai"],
    num_records,
)
destinations = np.random.choice(
    ["Jaipur", "Chandigarh", "Kolkata", "Chennai", "jaipur", "CHANDIGARH"],
    num_records,
)

# Simulated weights (kg) and base freight costs
actual_weights = np.random.uniform(1.0, 50.0, num_records)
charged_weights = actual_weights * np.random.choice(
    [1.0, 1.0, 1.0, 1.25, 0.85], num_records
)  # Revenue leakage traps
rates_per_kg = np.random.uniform(15, 30, num_records)
billing_amounts = charged_weights * rates_per_kg

# Build raw DataFrame
df_raw = pd.DataFrame(
    {
        "shipment_id": shipment_ids,
        "origin_hub": origins,
        "destination_hub": destinations,
        "actual_weight_kg": actual_weights,
        "charged_weight_kg": charged_weights,
        "billing_amount_inr": billing_amounts,
    }
)

# Inject intentional real-world anomalies
df_raw.loc[
    np.random.choice(df_raw.index, 350), "actual_weight_kg"
] = np.nan  # Missing weight records
duplicates = df_raw.sample(250)
df_raw = pd.concat(
    [df_raw, duplicates], ignore_index=True
)  # Duplicate shipments

print(
    f"  [+] Raw Dataset Created! Total Rows (including duplicates): {len(df_raw)}"
)

print("\nStep 2: Executing Automated Data Cleaning Pipeline...")

# 1. Remove duplicate shipments based on shipment_id
df_clean = df_raw.drop_duplicates(subset=["shipment_id"]).copy()

# 2. Standardize hub locations (Fix mixed casing)
df_clean["origin_hub"] = df_clean["origin_hub"].str.upper().str.strip()
df_clean["destination_hub"] = (
    df_clean["destination_hub"].str.upper().str.strip()
)

# 3. Handle missing values: fill actual weight with median weight
median_weight = round(df_clean["actual_weight_kg"].median(), 2)
df_clean["actual_weight_kg"] = df_clean["actual_weight_kg"].fillna(
    median_weight
)

# 4. Re-calculate missing or rounded financial metrics
df_clean["actual_weight_kg"] = df_clean["actual_weight_kg"].round(2)
df_clean["charged_weight_kg"] = df_clean["charged_weight_kg"].round(2)
df_clean["billing_amount_inr"] = df_clean["billing_amount_inr"].round(2)

# 5. Flag billing discrepancies for downstream SQL analysis
df_clean["weight_discrepancy_kg"] = (
    df_clean["charged_weight_kg"] - df_clean["actual_weight_kg"]
).round(2)

print("  [+] Data Cleaning & Standardization Complete!")
print(f"  [+] Clean Rows Remaining: {len(df_clean)}")

# Save clean output CSV in the project folder
output_path = "clean_logistics_data.csv"
df_clean.to_csv(output_path, index=False)
print(
    f"\nSUCCESS: Phase 1 Complete! Clean dataset saved locally to: {os.path.abspath(output_path)}"
)
