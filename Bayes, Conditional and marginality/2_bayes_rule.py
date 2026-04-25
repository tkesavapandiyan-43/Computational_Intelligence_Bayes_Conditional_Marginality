"""
Problem: Bayes' Theorem — Medical Diagnosis
============================================
A disease affects 1% of the population.
A test for the disease has:
  - Sensitivity (True Positive Rate) : 99%  → P(Positive | Disease)   = 0.99
  - Specificity (True Negative Rate) : 95%  → P(Negative | No Disease)= 0.95
  - False Positive Rate              :  5%  → P(Positive | No Disease)= 0.05

Question: If a person tests POSITIVE, what is the probability
          they actually have the disease?

Bayes' Rule Formula:
                        P(B|A) * P(A)
    P(A|B) = ---------------------------------
                          P(B)

    where P(B) = P(B|A)*P(A) + P(B|¬A)*P(¬A)     [Total Probability]
"""

# --- Given Values ---
P_Disease = 0.01                  # P(A)   — Prior: prevalence of disease
P_No_Disease = 1 - P_Disease      # P(¬A)  — Complement

P_Pos_given_Disease = 0.99        # P(B|A) — Sensitivity (True Positive Rate)
P_Pos_given_No_Disease = 0.05     # P(B|¬A)— False Positive Rate

# --- Step 1: Total Probability of Testing Positive  P(B) ---
P_Positive = (P_Pos_given_Disease * P_Disease) + \
             (P_Pos_given_No_Disease * P_No_Disease)

# --- Step 2: Apply Bayes' Theorem ---
#              P(B|A) * P(A)
# P(A|B) = -------------------
#                 P(B)

P_Disease_given_Pos = (P_Pos_given_Disease * P_Disease) / P_Positive

# --- Display Results ---
print("=" * 60)
print("     BAYES' THEOREM — MEDICAL DIAGNOSIS PROBLEM")
print("=" * 60)

print("\n--- Given ---")
print(f"  P(Disease)              = {P_Disease}")
print(f"  P(No Disease)           = {P_No_Disease}")
print(f"  P(Positive | Disease)   = {P_Pos_given_Disease}")
print(f"  P(Positive | No Disease)= {P_Pos_given_No_Disease}")

print("\n--- Step 1: Total Probability P(Positive) ---")
print(f"  P(Positive) = P(Pos|Disease)*P(Disease) + P(Pos|No Disease)*P(No Disease)")
print(f"              = ({P_Pos_given_Disease} × {P_Disease}) + ({P_Pos_given_No_Disease} × {P_No_Disease})")
print(f"              = {P_Pos_given_Disease * P_Disease:.4f} + {P_Pos_given_No_Disease * P_No_Disease:.4f}")
print(f"              = {P_Positive:.4f}")

print("\n--- Step 2: Bayes' Theorem ---")
print(f"  P(Disease | Positive) = P(Pos|Disease) × P(Disease) / P(Positive)")
print(f"                        = ({P_Pos_given_Disease} × {P_Disease}) / {P_Positive:.4f}")
print(f"                        = {P_Pos_given_Disease * P_Disease:.4f} / {P_Positive:.4f}")
print(f"                        = {P_Disease_given_Pos:.4f}")

print("\n--- Conclusion ---")
print(f"  Even with a POSITIVE test, the probability of actually")
print(f"  having the disease is only {P_Disease_given_Pos:.2%}")
print(f"  This is because the disease is rare (1% prevalence),")
print(f"  so most positive results are FALSE POSITIVES.")
print("=" * 60)
