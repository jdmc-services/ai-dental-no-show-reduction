import streamlit as st
import pandas as pd

st.set_page_config(page_title="Dental No-Show Recovery Assessment", layout="wide")

# -----------------------------
# Load data
# -----------------------------
patients_df = pd.read_csv("data/patients.csv")
appointments_df = pd.read_csv("data/appointments.csv")

# -----------------------------
# Risk scoring logic
# -----------------------------
def risk_level(no_shows):
    if no_shows >= 2:
        return "High"
    elif no_shows == 1:
        return "Medium"
    else:
        return "Low"

patients_df["risk_level"] = patients_df["total_no_shows"].apply(risk_level)

# Merge patient and appointment data
merged_df = appointments_df.merge(patients_df, on="patient_id", how="left")

# -----------------------------
# Existing dashboard metrics
# -----------------------------
total_appointments = len(appointments_df)
no_show_count = len(appointments_df[appointments_df["status"] == "No Show"])
completed_count = len(appointments_df[appointments_df["status"] == "Completed"])
scheduled_count = len(appointments_df[appointments_df["status"] == "Scheduled"])
historical_lost_revenue = appointments_df[
    appointments_df["status"] == "No Show"
]["estimated_value"].sum()

high_risk_count = len(patients_df[patients_df["risk_level"] == "High"])
medium_risk_count = len(patients_df[patients_df["risk_level"] == "Medium"])

# -----------------------------
# Buyer-facing header
# -----------------------------
st.title("Dental No-Show Demonstration — Synthetic Data")
st.warning("Fictional demonstration only. All included patient-style records and sample values were created as fictional examples. Use fictional inputs only; do not submit real patient, employer, client, student, credential, or nonpublic information.")
st.caption("Illustrative calculations, not measured practice outcomes. No patient outreach or scheduling integration is performed.")
st.subheader(
    "Explore a fictional practice scenario and how selected assumptions affect potential revenue and administrative estimates."
)

st.markdown("---")

# -----------------------------
# Quick Assessment Inputs
# -----------------------------
st.header("Quick Assessment")

col_a, col_b, col_c = st.columns(3)

with col_a:
    appointments_per_day = st.number_input(
        "Appointments per Day",
        min_value=1,
        value=20
    )

with col_b:
    avg_value = st.number_input(
        "Average Appointment Value ($)",
        min_value=1,
        value=150
    )

with col_c:
    no_show_rate = st.slider(
        "No-Show Rate (%)",
        min_value=0,
        max_value=50,
        value=20
    )

col_d, col_e = st.columns(2)

with col_d:
    admin_hours = st.number_input(
        "Weekly Staff Hours Spent on Reminders",
        min_value=0.0,
        value=10.0,
        step=0.5
    )

with col_e:
    hourly_rate = st.number_input(
        "Average Hourly Staff Cost ($)",
        min_value=1,
        value=20
    )

# -----------------------------
# Business calculations
# -----------------------------
monthly_appointments = appointments_per_day * 20
missed_appointments_est = monthly_appointments * (no_show_rate / 100)
lost_revenue_est = missed_appointments_est * avg_value

recoverable_revenue = lost_revenue_est * 0.30
hours_saved = admin_hours * 0.40
admin_savings_weekly = hours_saved * hourly_rate
admin_savings_monthly = admin_savings_weekly * 4

# -----------------------------
# Estimated impact metrics
# -----------------------------
st.header("Illustrative Scenario Estimates")
st.caption("Assumptions: 20 operating days per month; 30% recovery factor; 40% reduction in reminder administration time; four weeks per month for administrative estimates. These are hypothetical assumptions, not achieved outcomes or guaranteed savings.")

impact_col1, impact_col2, impact_col3 = st.columns(3)
impact_col1.metric("Monthly Lost Revenue", f"${lost_revenue_est:,.0f}")
impact_col2.metric("Recoverable Revenue", f"${recoverable_revenue:,.0f}")
impact_col3.metric("Monthly Admin Cost Savings", f"${admin_savings_monthly:,.0f}")

st.info(
    f"Under these fictional inputs, the model estimates about ${lost_revenue_est:,.0f} per month in potential missed-appointment value. "
    f"The assumed 30% recovery factor models roughly ${recoverable_revenue:,.0f} in potential revenue; this is not a measured or guaranteed outcome."
)

st.markdown("---")

# -----------------------------
# Current operational snapshot
# -----------------------------
st.header("Fictional Practice Snapshot")

ops_col1, ops_col2, ops_col3, ops_col4 = st.columns(4)
ops_col1.metric("Total Appointments", total_appointments)
ops_col2.metric("No-Shows", no_show_count)
ops_col3.metric("Completed", completed_count)
ops_col4.metric("Historical Lost Revenue", f"${historical_lost_revenue:,}")

st.markdown("---")

# -----------------------------
# At-risk patients
# -----------------------------
st.subheader("Fictional Patient-Style Records")
at_risk_df = patients_df[patients_df["risk_level"].isin(["High", "Medium"])][
    ["patient_id", "patient_name", "phone", "last_visit_date", "total_no_shows", "risk_level"]
]
st.dataframe(at_risk_df, use_container_width=True)

st.markdown("---")

# -----------------------------
# Missed appointments
# -----------------------------
st.subheader("Fictional Missed Appointments")
missed_df = merged_df[merged_df["status"] == "No Show"][
    [
        "appointment_id",
        "patient_name",
        "appointment_date",
        "procedure_type",
        "estimated_value",
        "risk_level",
        "phone",
    ]
]
st.dataframe(missed_df, use_container_width=True)

st.markdown("---")

# -----------------------------
# Full appointment list
# -----------------------------
st.subheader("All Fictional Appointments")
st.dataframe(merged_df, use_container_width=True)

st.markdown("---")

# -----------------------------
# Business insight
# -----------------------------
st.subheader("Business Insight")
st.info(
    f"The fictional dataset contains {no_show_count} missed appointments in the sample records, representing ${historical_lost_revenue:,} in unrealized revenue. "
    f"The risk labels are simple counts-based demonstration categories. They do not predict clinical risk or establish that outreach will improve outcomes."
)

st.markdown("---")

# -----------------------------
# Revenue recovery simulator
# -----------------------------
st.subheader("Revenue Recovery Simulator")
recovery_rate = st.slider("Expected No-Show Reduction (%)", 0, 100, 30)
potential_recovery = historical_lost_revenue * (recovery_rate / 100)

st.success(
    f"If no-shows are reduced by {recovery_rate}%, the fictional scenario models approximately ${potential_recovery:,.0f} per period."
)

st.markdown("---")

# -----------------------------
# Executive Summary
# -----------------------------
st.header("Executive Summary")

st.write(
    f"""
The fictional scenario models approximately **${lost_revenue_est:,.0f} per month** due to missed appointments.

Applying the illustrative 30% recovery assumption models **${recoverable_revenue:,.0f} monthly**.

Applying the illustrative 40% time-reduction assumption models about **{hours_saved:.1f} staff hours per week**, representing approximately **${admin_savings_monthly:,.0f} in monthly administrative savings**.

In your current sample data, there are **{high_risk_count} high-risk patients** and **{medium_risk_count} medium-risk patients** in this demonstration; these labels are not clinical recommendations.

The highest-impact opportunity is implementing automated patient communication workflows tied to scheduling, reminders, cancellations, and schedule recovery.
"""
)

st.markdown("---")

# -----------------------------
# Top recommendations
# -----------------------------
st.subheader("Top 3 Recommended Actions")
st.write("1. Automate appointment reminders using SMS and email.")
st.write("2. Trigger fast follow-up outreach when cancellations or no-shows occur.")
st.write("3. Prioritize repeat no-show patients for targeted confirmation workflows.")

st.markdown("---")

# -----------------------------
# Stronger CTA section
# -----------------------------
st.header("Discuss an Independent Advisory Engagement")

st.info("This public demonstration uses fictional data and does not establish real savings. Keep initial inquiries free of sensitive or confidential information.")

st.write(
    """
If you want a tailored breakdown of:

- Where your practice is losing revenue
- Which patients are most at risk
- What automation will recover the fastest value

Request a private assessment.
"""
)

st.markdown("### 👉 [Request a Private Assessment](https://calendly.com/jdmcservices/30min)")





