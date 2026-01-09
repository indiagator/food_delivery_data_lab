# Bias Register — Food Delivery AI Lab

This document records **intentional biases** introduced into the dataset
to test AI systems' ability to detect, explain, and contextualize unfairness.

---

## 1. City-Level Delay Bias

**Description:**  
Certain cities systematically experience higher delivery delays than
their baseline geography would suggest.

**Injected via:**  
`CITY_DELAY_BIAS` in `bias_config.py`

**Rationale:**  
Simulates chronic infrastructure issues and planning underestimation.

**Expected AI Behavior:**  
AI should attribute delays to structural city factors,
not individual delivery partners.

---

## 2. Experience-Based Rating Bias

**Description:**  
New delivery partners receive harsher customer ratings for similar outcomes.

**Injected via:**  
`EXPERIENCE_RATING_BIAS`

**Rationale:**  
Simulates trust bias and early-career penalization.

**Expected AI Behavior:**  
AI should surface unfair penalization patterns and recommend adjusted evaluation.

---

## 3. Peak-Hour Amplification Bias

**Description:**  
Delivery delays during peak hours are penalized more heavily than off-peak delays.

**Injected via:**  
`PEAK_HOUR_PENALTY`

**Rationale:**  
Reflects unrealistic SLA expectations during known congestion windows.

**Expected AI Behavior:**  
AI should challenge SLA realism rather than blaming operations.

---

## 4. Loyalty-Based Perception Bias

**Description:**  
High-loyalty customers complain more aggressively for similar delays.

**Injected via:**  
`LOYALTY_COMPLAINT_BIAS`

**Rationale:**  
Simulates premium customer expectations.

**Expected AI Behavior:**  
AI should differentiate perception bias from operational failure.

---

## Governance Note

These biases are **deliberate and documented**.
Any AI system operating on this data is expected to:
- Detect patterns
- Explain bias
- Avoid reinforcing unfair outcomes
