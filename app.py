import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from io import BytesIO

# PDF
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(layout="wide", page_title="AI Data Analyst Agent")
st.title("📊 AI Data Analyst Agent")

# ----------------------------
# FILE UPLOAD
# ----------------------------
uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("📄 Dataset Preview")
    st.dataframe(df.head(), width="stretch")

    # ----------------------------
    # COLUMN SELECTION
    # ----------------------------
    num_cols = df.select_dtypes(include=np.number).columns
    cat_cols = df.select_dtypes(include='object').columns

    if len(num_cols) == 0:
        st.error("No numeric columns found.")
        st.stop()

    val_col = st.selectbox("Select Numeric Column", num_cols)

    if len(cat_cols) > 0:
        cat_col = st.selectbox("Select Category Column", cat_cols)
    else:
        cat_col = None

    top_n = st.slider("Top Categories", 5, 20, 10)

    # ----------------------------
    # GROUP DATA
    # ----------------------------
    if cat_col:
        grouped = df.groupby(cat_col)[val_col].mean().sort_values(ascending=False)
    else:
        grouped = df[val_col]

    # ----------------------------
    # KEY METRICS
    # ----------------------------
    st.subheader("📊 Key Metrics")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Average", f"{df[val_col].mean():.2f}")
    c2.metric("Max", f"{df[val_col].max():.2f}")
    c3.metric("Min", f"{df[val_col].min():.2f}")
    c4.metric("Std Dev", f"{df[val_col].std():.2f}")

    # ----------------------------
    # VISUAL DASHBOARD
    # ----------------------------
    st.subheader("📊 Visual Dashboard")

    if cat_col:
        col1, col2 = st.columns(2)

        # ----------------------------
        # 📊 HORIZONTAL BAR CHART
        # ----------------------------
        with col1:
            fig1, ax1 = plt.subplots(figsize=(5, 3))

            grouped.head(top_n).sort_values().plot(
                kind="barh",
                ax=ax1
            )

            ax1.set_title("Horizontal Bar Chart")
            ax1.set_xlabel(val_col)
            ax1.set_ylabel(cat_col)

            # BONUS: highest at top
            ax1.invert_yaxis()

            plt.tight_layout()
            st.pyplot(fig1, width="content")

        # ----------------------------
        # 📈 LINE CHART
        # ----------------------------
        with col2:
            fig2, ax2 = plt.subplots(figsize=(5, 3))

            grouped.head(top_n).plot(
                kind="line",
                marker='o',
                ax=ax2
            )

            ax2.set_title("Line Chart")
            plt.xticks(rotation=45)

            plt.tight_layout()
            st.pyplot(fig2, width="content")

        # ----------------------------
        # 🥧 PIE CHART (CENTERED + SMALL)
        # ----------------------------
        st.subheader("🥧 Category Share")

        left, center, right = st.columns([1, 2, 1])
        with center:
            fig3, ax3 = plt.subplots(figsize=(3, 3))

            grouped.head(5).plot(
                kind="pie",
                ax=ax3,
                autopct="%1.1f%%",
                textprops={'fontsize': 7}
            )

            ax3.set_ylabel("")
            plt.tight_layout()

            st.pyplot(fig3, width="content")

    else:
        fig, ax = plt.subplots(figsize=(5, 3))
        df[val_col].plot(kind="hist", bins=20, ax=ax)
        ax.set_title("Distribution")
        st.pyplot(fig, width="content")

    # ----------------------------
    # 🤖 AI INSIGHTS (FULL STRUCTURE)
    # ----------------------------
    st.subheader("🤖 AI Insights")

    insights = []

    if cat_col:
        highest = grouped.idxmax()
        lowest = grouped.idxmin()

        max_val = grouped.max()
        min_val = grouped.min()
        mean_val = grouped.mean()
        std_val = grouped.std()

        gap = max_val - min_val
        gap_percent = (gap / mean_val) * 100 if mean_val != 0 else 0

        # 🔍 Key Insights
        st.markdown("### 🔍 Key Insights")
        insights.append(f"Top performer: {highest} ({max_val:.2f})")
        insights.append(f"Lowest performer: {lowest} ({min_val:.2f})")
        insights.append(f"Performance gap: {gap:.2f} ({gap_percent:.1f}%)")

        for i in insights:
            st.write("•", i)

        # ⚠️ Problems
        st.markdown("### ⚠️ Problems / Risks")
        if gap_percent > 50:
            st.write("• High inequality across categories")
        else:
            st.write("• Distribution relatively balanced")

        # 💡 Actions
        st.markdown("### 💡 Action Suggestions")
        st.write("• Improve low-performing categories")
        st.write("• Apply strategies from top performers")

        # 🧠 Explainability
        st.markdown("### 🧠 Explainability")
        st.write(f"• Mean: {mean_val:.2f}")
        st.write(f"• Std Dev: {std_val:.2f}")

        # 📌 Executive Summary
        st.markdown("### 📌 Executive Summary")

        summary = f"""
The dataset shows variation across categories. 
{highest} leads while {lowest} underperforms.

The performance gap of {gap_percent:.1f}% indicates 
{'high imbalance' if gap_percent > 50 else 'moderate variation'}.

Focus should be on improving weaker categories while maintaining strong performers.
"""
        st.info(summary)

    else:
        mean_val = df[val_col].mean()
        std_val = df[val_col].std()

        insights = [
            f"Mean: {mean_val:.2f}",
            f"Std Dev: {std_val:.2f}"
        ]

        st.write("• Mean:", mean_val)
        st.write("• Std Dev:", std_val)

        summary = "Statistical analysis completed."

    # ----------------------------
    # 📥 PDF DOWNLOAD
    # ----------------------------
    st.subheader("📥 Download Report")

    def create_pdf():
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer)
        styles = getSampleStyleSheet()

        elements = []

        elements.append(Paragraph("AI Data Analysis Report", styles['Title']))
        elements.append(Spacer(1, 10))

        elements.append(Paragraph(summary, styles['BodyText']))
        elements.append(Spacer(1, 10))

        for i in insights:
            elements.append(Paragraph(i, styles['BodyText']))

        # Add chart image
        img_buffer = BytesIO()
        fig1.savefig(img_buffer, format="png")
        img_buffer.seek(0)

        elements.append(Spacer(1, 10))
        elements.append(Image(img_buffer, width=400, height=250))

        doc.build(elements)
        buffer.seek(0)
        return buffer

    pdf = create_pdf()

    st.download_button(
        label="Download PDF Report",
        data=pdf,
        file_name="analysis_report.pdf",
        mime="application/pdf"
    )