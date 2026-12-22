# Mitus AI × eSteps Health — Nutrition & Mobility Case

Practice case for **Zero Family Clinic** (patient: Hédi Mansour, file `ZFC-0417`, visit `25/11/2026`).

## Deliverables
- **Digital form & clinician view**: `app.py` (Streamlit + Plotly), with a period filter, smart-insole step chart (`hedi_daily_steps.csv`), human-in-the-loop review, and JSON export.
- **Screenshots**: clinician view and patient form captures.

## Alert Rules (Plain Words)
*The app suggests; the dietitian decides.*
1. **Unplanned weight loss**: flag if weight drops **≥ 5% over 6 months** (Hédi: 74 kg → 68 kg, **-8.1%**).
2. **Reduced intake / mechanical barrier**: flag if appetite is below normal **and** meals are `< 3/day` or chewing/denture pain is reported.
3. **Mobility / fall risk**: flag if a recent fall occurred or if a sharp step drop / unworn insole streak appears (review gait, home safety, and wear adherence).

## DNA Report Decision (Quarantine)
The consumer DNA report (`hedi_genetic_report.png`, GeneStep) is **quarantined** and **never** used to compute protein or calorie targets:
- It is a non-diagnostic wellness report with limited-to-moderate evidence (e.g., *ACTN3* XX does not justify an automatic +30% protein target).
- Any lab check (*VDR* / vitamin D, *MTHFR* / folate) or diet change requires clinical judgment and a physician/dietitian decision.

## Spot the Mistakes (4 Fixes)
1. **Automatic +30% protein / 1.6 g/kg/day from ACTN3 XX**: *ACTN3* has limited evidence and should not auto-set clinical targets. Fix: keep targets driven by clinical assessment and dietitian review.
2. **Identity & DNA in the same table**: mixing name/DOB/file ID with consumer DNA data increases privacy/governance risk. Fix: separate patient identity/clinical records from quarantined external wellness uploads.
3. **Auto-sending the diet plan**: skipping human sign-off risks unsafe advice. Fix: require explicit dietitian approval before sharing or exporting a plan.
4. **Calling 74 kg → 68 kg "normal at his age"**: an ~8.1% 6-month drop in a 71-year-old is a clinical red flag. Fix: trigger nutrition and fall-risk review.

## Try It for Real (Hédi, 71 — 3 Friction Points)
1. **Dates, units, and multi-field forms**: small text/number inputs and 6-month recall can slow down an older adult.
2. **Ambiguous options & caregiver handoff**: distinguishing *less than before*, denture pain, and partial help from family/daughter.
3. **Unworn insole gaps**: days with `0` wear hours (or short wear) can look like recovery if not separated from missing data.
