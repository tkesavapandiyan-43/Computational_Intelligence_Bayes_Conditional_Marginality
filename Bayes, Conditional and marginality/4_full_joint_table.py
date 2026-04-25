"""
Problem: Full Joint Probability Table — Weather & Commute
==========================================================
Two random variables:
  Weather (W) : {Sunny, Rainy}
  Commute (C) : {On-Time, Late}

Given:
  Prior Probabilities:
    P(Sunny) = 0.7,   P(Rainy) = 0.3

  Conditional Probabilities:
    P(On-Time | Sunny) = 0.9     P(Late | Sunny) = 0.1
    P(On-Time | Rainy) = 0.4     P(Late | Rainy) = 0.6

Tasks:
  1. Construct the Full Joint Probability Table
  2. Find marginal probabilities from the joint table
  3. Find P(Rainy | Late) using the joint table — verifying Bayes' rule
"""

import itertools

# ──────────────────────────────────────────────
# Step 1: Define Priors and Conditionals
# ──────────────────────────────────────────────
prior = {
    'Sunny': 0.7,
    'Rainy': 0.3
}

conditional = {
    ('On-Time', 'Sunny'): 0.9,   # P(On-Time | Sunny)
    ('Late',    'Sunny'): 0.1,   # P(Late    | Sunny)
    ('On-Time', 'Rainy'): 0.4,   # P(On-Time | Rainy)
    ('Late',    'Rainy'): 0.6,   # P(Late    | Rainy)
}

weather_vals = ['Sunny', 'Rainy']
commute_vals = ['On-Time', 'Late']

# ──────────────────────────────────────────────
# Step 2: Build the Full Joint Table
#   P(W, C) = P(C | W) × P(W)
# ──────────────────────────────────────────────
joint = {}
for w, c in itertools.product(weather_vals, commute_vals):
    joint[(w, c)] = conditional[(c, w)] * prior[w]

print("=" * 60)
print("  FULL JOINT PROBABILITY TABLE:  P(Weather, Commute)")
print("=" * 60)

# Print header
print(f"\n{'':>12} | {'On-Time':>10} | {'Late':>10} | {'P(Weather)':>10}")
print("-" * 52)

for w in weather_vals:
    row_on_time = joint[(w, 'On-Time')]
    row_late    = joint[(w, 'Late')]
    row_sum     = row_on_time + row_late
    print(f"{w:>12} | {row_on_time:>10.4f} | {row_late:>10.4f} | {row_sum:>10.4f}")

# Column marginals
col_on_time = sum(joint[(w, 'On-Time')] for w in weather_vals)
col_late    = sum(joint[(w, 'Late')]    for w in weather_vals)
total       = col_on_time + col_late
print("-" * 52)
print(f"{'P(Commute)':>12} | {col_on_time:>10.4f} | {col_late:>10.4f} | {total:>10.4f}")

# ──────────────────────────────────────────────
# Step 3: Marginal Probabilities from Joint Table
# ──────────────────────────────────────────────
print("\n" + "=" * 60)
print("  MARGINAL PROBABILITIES (from the Joint Table)")
print("=" * 60)

print("\n  Marginal of Weather (summing over Commute):")
for w in weather_vals:
    marginal_w = sum(joint[(w, c)] for c in commute_vals)
    print(f"    P({w:>6}) = {marginal_w:.4f}")

print("\n  Marginal of Commute (summing over Weather):")
for c in commute_vals:
    marginal_c = sum(joint[(w, c)] for w in weather_vals)
    print(f"    P({c:>7}) = {marginal_c:.4f}")

# ──────────────────────────────────────────────
# Step 4: Conditional from Joint — P(Rainy | Late)
#   P(Rainy | Late) = P(Rainy, Late) / P(Late)
# ──────────────────────────────────────────────
print("\n" + "=" * 60)
print("  CONDITIONAL FROM JOINT TABLE — P(Rainy | Late)")
print("=" * 60)

P_Rainy_and_Late = joint[('Rainy', 'Late')]
P_Late = sum(joint[(w, 'Late')] for w in weather_vals)
P_Rainy_given_Late = P_Rainy_and_Late / P_Late

print(f"\n  P(Rainy, Late) = {P_Rainy_and_Late:.4f}")
print(f"  P(Late)        = {P_Late:.4f}")
print(f"\n  P(Rainy | Late) = P(Rainy, Late) / P(Late)")
print(f"                  = {P_Rainy_and_Late:.4f} / {P_Late:.4f}")
print(f"                  = {P_Rainy_given_Late:.4f}")

# ──────────────────────────────────────────────
# Step 5: Verify with Bayes' Rule
#   P(Rainy|Late) = P(Late|Rainy)*P(Rainy) / P(Late)
# ──────────────────────────────────────────────
print("\n" + "=" * 60)
print("  VERIFICATION USING BAYES' RULE")
print("=" * 60)

P_Late_given_Rainy = conditional[('Late', 'Rainy')]
P_Rainy = prior['Rainy']
bayes_result = (P_Late_given_Rainy * P_Rainy) / P_Late

print(f"\n  P(Late | Rainy) = {P_Late_given_Rainy}")
print(f"  P(Rainy)        = {P_Rainy}")
print(f"  P(Late)         = {P_Late:.4f}")
print(f"\n  Bayes: P(Rainy|Late) = ({P_Late_given_Rainy} × {P_Rainy}) / {P_Late:.4f}")
print(f"                       = {P_Late_given_Rainy * P_Rainy:.4f} / {P_Late:.4f}")
print(f"                       = {bayes_result:.4f}")
print(f"\n  Joint Table answer matches Bayes' Rule? {abs(P_Rainy_given_Late - bayes_result) < 1e-10}")
print("=" * 60)
