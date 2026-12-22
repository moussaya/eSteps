# Mitus AI × eSteps Health — Nutrition & Mobility Case

Practice case for **Zero Family Clinic** (patient: Hédi Mansour, file `ZFC-0417`, visit `25/11/2026`).

## 01 & 02 — Digital Form & Clinician View
- **App**: `app.py` (Streamlit + Plotly)
- **Data**: `hedi_daily_steps.csv` (90 days of smart-insole step counts, 7-day moving average, fall markers, and unworn insole days)
- **Key features**:
  - **Patient form** tab: digitizes Hédi's paper nutrition form (identity, DOB, file ID, height, current & 6-month weight, unplanned loss, meals/day, appetite, chewing/denture pain, falls, and a quarantined DNA attachment toggle) synced live with the clinician view.
  - **Clinician view** tab: KPI cards (6-month weight delta, BMI, mean steps, meals/day), period filter, Plotly chart, 3 suggested alert rules, dietitian decision/approval workflow, JSON export, and an isolated DNA quarantine banner.

## 03 — Alert Rules (Plain Words)
*The app suggests; the dietitian decides.*
1. **Unplanned weight loss**: flag if weight drops **≥ 5% over 6 months** (Hédi: 74 kg → 68 kg, **-8.1%**).
2. **Reduced intake / mechanical barrier**: flag if appetite is below normal **and** meals are `< 3/day` or chewing/denture pain is reported.
3. **Mobility / fall risk**: flag if a recent fall occurred or if a sharp step drop / unworn insole streak appears (review gait, home safety, and wear adherence).

## 04 — DNA Report Decision (Quarantine)
The consumer DNA report (`hedi_genetic_report.png`, GeneStep) is **quarantined** and **never** used to compute protein or calorie targets:
- It is a non-diagnostic wellness report with limited-to-moderate evidence (*ACTN3* XX = limited; *VDR* Ff = limited to moderate; *MTHFR* CT = moderate).
- An *ACTN3* XX result does **not** justify automatically increasing protein by 30% or setting a `1.6 g/kg/day` target.
- Any follow-up (e.g., vitamin D or folate labs, or diet adjustments) requires physician judgment and dietitian review.

## Spot the Mistakes (4 Fixes)
1. **Automatic +30% protein / `1.6 g/kg/day` from ACTN3 XX**
   - *Why*: consumer wellness DNA is not diagnostic and has limited evidence for automated nutrition targets.
   - *Fix*: exclude genetic reports from automated target formulas; let the clinician/dietitian set targets.
2. **Identity & DNA in the same table**
   - *Why*: storing name, DOB, and file ID alongside DNA data increases privacy and governance exposure.
   - *Fix*: isolate/quarantine external DNA artifacts in a separate restricted structure with auditability.
3. **Auto-sending the diet plan to the patient**
   - *Why*: bypassing human sign-off risks unsafe advice given denture pain, reduced appetite, or fall history.
   - *Fix*: enforce *the app suggests; the dietitian decides* before sharing or exporting any plan.
4. **Calling 74 kg → 68 kg in 6 months "normal at his age"**
   - *Why*: an ~8.1% 6-month weight drop in a 71-year-old exceeds the ≥ 5% warning threshold and compounds fall risk.
   - *Fix*: trigger a priority nutrition, clinical, and fall-prevention review.

## Try It for Real (Hédi, 71 — 3 Things That Would Slow Him Down)
1. **Small inputs & 6-month recall**: entering exact weights/dates from 6 months ago and navigating dense form fields.
2. **Ambiguous choices & caregiver handoff**: distinguishing *less than before*, denture pain, and partial help from family/caregivers.
3. **Unworn insole gaps**: days with `0` wear hours can be misread as inactivity/recovery if not clearly separated from missing data.

## Decision Log
- **First & why**: built the Streamlit digital form and clinician view first so the core workflow, period filtering, and human-in-the-loop flags were testable end-to-end.
- **Left out**: live cloud hosting and real user testing with a 71-year-old due to time constraints.
- **Next**: enforce stricter storage separation between identity and quarantined DNA uploads, validate thresholds with a dietitian/physician, and run a caregiver walkthrough.
