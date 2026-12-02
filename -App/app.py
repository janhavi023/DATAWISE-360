
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="DATAWISE 360",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #0B1120;
    color: white;
}

h1, h2, h3 {
    color: white !important;
}

[data-testid="stMetric"] {
    background-color: #17243A;
    border: 1px solid #263B59;
    padding: 20px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #38BDF8 !important;
}

[data-testid="stMetricLabel"] {
    color: #A8B8D0 !important;
}

[data-testid="stSidebar"] {
    background-color: #111C30;
}

hr {
    border-color: #263B59;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. DATA DIRECTORY
# ==========================================

DATA_DIR = Path(__file__).parent.parent / "App" / "data"

# ==========================================
# 4. DATA LOADING
# ==========================================

@st.cache_data
def load_csv(filename):
    file_path = DATA_DIR / filename

    if not file_path.exists():
        st.error(f"File not found: {filename}")
        return pd.DataFrame()

    return pd.read_csv(file_path)


master_kpi = load_csv("DATAWISE_360_Master_KPI.csv")

monthly_revenue = load_csv(
    "DATAWISE_Monthly_Business_Revenue.csv"
)

category_data = load_csv(
    "DATAWISE_Category_Performance.csv"
)

customer_data = load_csv(
    "DATAWISE_Customer_Purchase_Behavior.csv"
)

seller_data = load_csv(
    "DATAWISE_Seller_State_Analysis.csv"
)

payment_data = load_csv(
    "DATAWISE_Business_Payment_Analysis.csv"
)

delivery_data = load_csv(
    "DATAWISE_Delivery_Performance.csv"
)

quality_data = load_csv(
    "DATAWISE_Data_Quality_Score.csv"
)

# ==========================================
# 5. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("📊 DATAWISE 360")

st.sidebar.markdown("---")

st.sidebar.info("""
**Business Intelligence Platform**

Dataset: Olist Brazilian E-Commerce

Period: 2016–2018

Technology:
Python | Pandas | Plotly | Streamlit
""")

page = st.sidebar.selectbox(
    "Select Dashboard",
    [
        "Overview",
        "Sales Intelligence",
        "Customer Intelligence",
        "Product Intelligence",
        "Seller Intelligence",
        "Payment Intelligence",
        "Delivery Intelligence",
        "Data Trust"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("DATAWISE 360 | Business Analytics")

# ==========================================
# 6. MAIN HEADER
# ==========================================

st.markdown("""
<div style="
background:linear-gradient(120deg,#17243A,#123B5A);
padding:28px;
border-radius:15px;
border-left:6px solid #38BDF8;
margin-bottom:25px;
">
<h1 style="color:white;margin:0;">
📊 DATAWISE 360
</h1>
<p style="color:#BAE6FD;font-size:16px;">
AI-Powered Business Decision Intelligence & Data Trust Platform
</p>
<p style="color:#CBD5E1;font-size:13px;">
Retail Analytics | Customer Intelligence | Business Performance | Data Quality
</p>
</div>
""", unsafe_allow_html=True)

st.header(page)

# ==========================================
# 7. OVERVIEW DASHBOARD
# ==========================================

if page == "Overview":

    st.subheader("Business Performance Overview")

    def get_kpi(metric):
        if master_kpi.empty:
            return 0

        result = master_kpi.loc[
            master_kpi["Metric"] == metric, "Value"
        ]

        return result.iloc[0] if not result.empty else 0

    revenue = get_kpi("Total Product Revenue")
    orders = get_kpi("Total Delivered Orders")
    customers = get_kpi("Total Unique Customers")
    products = get_kpi("Total Unique Products")
    sellers = get_kpi("Total Active Sellers")
    rating = get_kpi("Average Review Rating")

    col1, col2, col3 = st.columns(3)

    col1.metric("💰 Total Revenue", f"₹{revenue:,.2f}")
    col2.metric("📦 Delivered Orders", f"{orders:,.0f}")
    col3.metric("👥 Total Customers", f"{customers:,.0f}")

    col4, col5, col6 = st.columns(3)

    col4.metric("🛍️ Total Products", f"{products:,.0f}")
    col5.metric("🏪 Active Sellers", f"{sellers:,.0f}")
    col6.metric("⭐ Average Rating", f"{rating:.2f}/5")

    st.markdown("---")

    st.subheader("Master Business KPI Summary")

    st.dataframe(
        master_kpi,
        use_container_width=True,
        hide_index=True
    )
    # ==========================================
    # INTERACTIVE DATE RANGE FILTER
    # ==========================================

    st.markdown("---")
    st.subheader("📅 Interactive Date Range Filter")

    available_months = sorted(
        monthly_revenue["Year_Month"].astype(str).unique()
    )

    selected_months = st.select_slider(
        "Select Analysis Period",
        options=available_months,
        value=(available_months[0], available_months[-1])
    )

    filtered_monthly_revenue = monthly_revenue[
        (monthly_revenue["Year_Month"].astype(str) >= selected_months[0]) &
        (monthly_revenue["Year_Month"].astype(str) <= selected_months[1])
    ]

    st.caption(
        f"Showing data from {selected_months[0]} to {selected_months[1]}"
    )

    # Filtered Revenue KPI
    filtered_revenue = filtered_monthly_revenue["Total_Revenue"].sum()

    filtered_orders = filtered_monthly_revenue["Total_Orders"].sum()

    col1, col2 = st.columns(2)

    col1.metric("Selected Period Revenue", f"₹{filtered_revenue:,.2f}")
    col2.metric("Selected Period Orders", f"{filtered_orders:,.0f}")

    if not monthly_revenue.empty:

        st.markdown("---")
        st.subheader("Monthly Revenue Trend")

        fig = px.line(
           filtered_monthly_revenue,
            x="Year_Month",
            y="Total_Revenue",
            markers=True,
            title="Monthly Business Revenue"
        )

        fig.update_layout(
            template="plotly_dark",
            height=450,
            hovermode="x unified",
            xaxis_tickangle=-45
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")
        st.subheader("Revenue vs Orders Analysis")

        fig = px.scatter(
            filtered_monthly_revenue,
            x="Total_Orders",
            y="Total_Revenue",
            hover_name="Year_Month",
            size="Total_Revenue",
            color="Total_Orders",
            title="Monthly Revenue vs Total Orders"
        )

        fig.update_layout(
            template="plotly_dark",
            height=450
        )

        st.plotly_chart(fig, use_container_width=True)

    if not category_data.empty:

        st.markdown("---")
        st.subheader("Top 10 Product Categories")

        top_categories = category_data.nlargest(
            10, "Total_Revenue"
        ).sort_values("Total_Revenue")

        fig = px.bar(
            top_categories,
            x="Total_Revenue",
            y="product_category_name_english",
            orientation="h",
            color="Total_Revenue",
            text_auto=".2s",
            title="Top Categories by Revenue"
        )

        fig.update_layout(
            template="plotly_dark",
            height=500
        )

        st.plotly_chart(fig, use_container_width=True)

    # ==========================================
    # CUSTOMER SEGMENT ANALYSIS
    # ==========================================

    st.markdown("---")
    st.subheader("Customer Spending Segment Analysis")

    customer_segments = pd.read_csv(
        DATA_DIR / "DATAWISE_Business_Customer_Segments.csv"
    )

    fig = px.pie(
    customer_segments,
    names="Spending_Segment",
    values="Total_Customers",
    hole=0.45,
    title="Customer Spending Segment Distribution",
    color="Spending_Segment"
)

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    fig.update_layout(
        template="plotly_dark",
        height=500
    )

    st.plotly_chart(fig, use_container_width=True)

    # ==========================================
    # TOP 10 PRODUCT CATEGORIES
    # ==========================================

    st.markdown("---")
    st.subheader("Top 10 Product Categories by Revenue")

    category_data = pd.read_csv(
        DATA_DIR / "DATAWISE_Category_Performance.csv"
    )

    top_categories = category_data.nlargest(
        10, "Total_Revenue"
    ).sort_values(
        "Total_Revenue",
        ascending=True
    )

    fig = px.bar(
        top_categories,
        x="Total_Revenue",
        y="product_category_name_english",
        orientation="h",
        color="Total_Revenue",
        text_auto=".2s",
        title="Highest Revenue Generating Categories",
        labels={
            "Total_Revenue": "Total Revenue",
            "product_category_name_english": "Product Category"
        }
    )

    fig.update_layout(
        template="plotly_dark",
        height=550,
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

    # ==========================================
    # DOWNLOAD BUSINESS REPORTS
    # ==========================================

    st.markdown("---")
    st.subheader("📥 Download Business Reports")

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="Download Monthly Revenue Report",
            data=monthly_revenue.to_csv(index=False).encode("utf-8"),
            file_name="DATAWISE_Monthly_Revenue_Report.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:
        st.download_button(
            label="Download Master KPI Report",
            data=master_kpi.to_csv(index=False).encode("utf-8"),
            file_name="DATAWISE_Master_KPI_Report.csv",
            mime="text/csv",
            use_container_width=True
        )
# ==========================================
# 8. SALES INTELLIGENCE
# ==========================================

elif page == "Sales Intelligence":

    st.subheader("Sales Performance Analysis")

    if not monthly_revenue.empty:

        total_revenue = monthly_revenue["Total_Revenue"].sum()
        total_orders = monthly_revenue["Total_Orders"].sum()
        total_freight = monthly_revenue["Total_Freight"].sum()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Revenue", f"₹{total_revenue:,.2f}")
        col2.metric("Total Orders", f"{total_orders:,.0f}")
        col3.metric("Total Freight", f"₹{total_freight:,.2f}")

        st.markdown("---")
        st.subheader("Monthly Sales Trend")

        fig = px.line(
            monthly_revenue,
            x="Year_Month",
            y="Total_Revenue",
            markers=True,
            title="Monthly Revenue Trend"
        )

        fig.update_layout(
            template="plotly_dark",
            height=450,
            hovermode="x unified"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Revenue vs Orders")

        fig = px.scatter(
            monthly_revenue,
            x="Total_Orders",
            y="Total_Revenue",
            size="Total_Revenue",
            color="Total_Orders",
            hover_name="Year_Month"
        )

        fig.update_layout(template="plotly_dark")

        st.plotly_chart(fig, use_container_width=True)


# ==========================================
# 9. CUSTOMER INTELLIGENCE
# ==========================================

elif page == "Customer Intelligence":

    st.subheader("Customer Intelligence Analysis")

    if not customer_data.empty:

        total_customers = customer_data[
            "customer_unique_id"
        ].nunique()

        total_spending = customer_data[
            "Total_Spending"
        ].sum()

        avg_order_value = customer_data[
            "Average_Order_Value"
        ].mean()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Customers", f"{total_customers:,.0f}")
        col2.metric("Total Spending", f"₹{total_spending:,.2f}")
        col3.metric("Average Order Value", f"₹{avg_order_value:,.2f}")

        st.markdown("---")
        st.subheader("Top 10 Customers by Spending")

        top_customers = customer_data.nlargest(
            10, "Total_Spending"
        ).sort_values("Total_Spending")

        fig = px.bar(
            top_customers,
            x="Total_Spending",
            y="customer_unique_id",
            orientation="h",
            color="Total_Spending",
            text_auto=".2s"
        )

        fig.update_layout(
            template="plotly_dark",
            height=550
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Customer Purchase Behaviour")

        st.dataframe(
            customer_data.sort_values(
                "Total_Spending",
                ascending=False
            ),
            use_container_width=True,
            hide_index=True
        )

    # ==========================================
    # DOWNLOAD CUSTOMER REPORTS
    # ==========================================

    st.markdown("---")
    st.subheader("📥 Download Customer Reports")

    customer_clv = pd.read_csv(
        DATA_DIR / "DATAWISE_Customer_Historical_CLV.csv"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="Download Customer Purchase Report",
            data=customer_data.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="DATAWISE_Customer_Purchase_Report.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:
        st.download_button(
            label="Download Customer CLV Report",
            data=customer_clv.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="DATAWISE_Customer_Historical_CLV.csv",
            mime="text/csv",
            use_container_width=True
        )
# ==========================================
# 10. PRODUCT INTELLIGENCE
# ==========================================

elif page == "Product Intelligence":

    st.subheader("Product Performance Analysis")

    if not category_data.empty:

        total_products = category_data[
            "Total_Products"
        ].sum()

        total_quantity = category_data[
            "Total_Quantity_Sold"
        ].sum()

        total_revenue = category_data[
            "Total_Revenue"
        ].sum()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Products", f"{total_products:,.0f}")
        col2.metric("Quantity Sold", f"{total_quantity:,.0f}")
        col3.metric("Total Revenue", f"₹{total_revenue:,.2f}")

        st.markdown("---")
        st.subheader("Top 10 Categories by Revenue")

        top_categories = category_data.nlargest(
            10, "Total_Revenue"
        ).sort_values("Total_Revenue")

        fig = px.bar(
            top_categories,
            x="Total_Revenue",
            y="product_category_name_english",
            orientation="h",
            color="Total_Revenue",
            text_auto=".2s"
        )

        fig.update_layout(
            template="plotly_dark",
            height=550
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            category_data,
            use_container_width=True,
            hide_index=True
        )

    # ==========================================
    # DOWNLOAD PRODUCT REPORTS
    # ==========================================

    st.markdown("---")
    st.subheader("📥 Download Product Reports")

    product_performance = pd.read_csv(
        DATA_DIR / "DATAWISE_Product_Performance.csv"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="Download Product Performance",
            data=product_performance.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="DATAWISE_Product_Performance.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:
        st.download_button(
            label="Download Category Performance",
            data=category_data.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="DATAWISE_Category_Performance.csv",
            mime="text/csv",
            use_container_width=True
        )
# ==========================================
# 11. SELLER INTELLIGENCE
# ==========================================

elif page == "Seller Intelligence":

    st.subheader("Seller Performance Analysis")

    if not seller_data.empty:

        total_sellers = seller_data[
            "Total_Sellers"
        ].sum()

        total_orders = seller_data[
            "Total_Orders"
        ].sum()

        total_revenue = seller_data[
            "Total_Revenue"
        ].sum()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Sellers", f"{total_sellers:,.0f}")
        col2.metric("Total Orders", f"{total_orders:,.0f}")
        col3.metric("Total Revenue", f"₹{total_revenue:,.2f}")

        st.markdown("---")
        st.subheader("Seller Revenue by State")

        top_states = seller_data.nlargest(
            10, "Total_Revenue"
        ).sort_values("Total_Revenue")

        fig = px.bar(
            top_states,
            x="Total_Revenue",
            y="seller_state",
            orientation="h",
            color="Total_Revenue",
            text_auto=".2s"
        )

        fig.update_layout(
            template="plotly_dark",
            height=500
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            seller_data.sort_values(
                "Total_Revenue",
                ascending=False
            ),
            use_container_width=True,
            hide_index=True
        )

    # ==========================================
    # DOWNLOAD SELLER REPORTS
    # ==========================================

    st.markdown("---")
    st.subheader("📥 Download Seller Reports")

    seller_revenue_report = pd.read_csv(
        DATA_DIR / "DATAWISE_Seller_Revenue_Analysis.csv"
    )

    seller_delivery_report = pd.read_csv(
        DATA_DIR / "DATAWISE_Seller_Delivery_Analysis.csv"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="Download Seller Revenue Report",
            data=seller_revenue_report.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="DATAWISE_Seller_Revenue_Analysis.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:
        st.download_button(
            label="Download Seller Delivery Report",
            data=seller_delivery_report.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="DATAWISE_Seller_Delivery_Analysis.csv",
            mime="text/csv",
            use_container_width=True
        )
# ==========================================
# 12. PAYMENT INTELLIGENCE
# ==========================================

elif page == "Payment Intelligence":

    st.subheader("Payment Intelligence Analysis")

    if not payment_data.empty:

        total_payment = payment_data[
            "Total_Payment"
        ].sum()

        total_transactions = payment_data[
            "Total_Transactions"
        ].sum()

        total_orders = payment_data[
            "Unique_Orders"
        ].sum()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Payment", f"₹{total_payment:,.2f}")
        col2.metric("Total Transactions", f"{total_transactions:,.0f}")
        col3.metric("Unique Orders", f"{total_orders:,.0f}")

        st.markdown("---")
        st.subheader("Payment Method Performance")

        fig = px.bar(
            payment_data,
            x="payment_type",
            y="Total_Payment",
            color="payment_type",
            text_auto=".2s"
        )

        fig.update_layout(
            template="plotly_dark",
            height=450,
            showlegend=False
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            payment_data,
            use_container_width=True,
            hide_index=True
        )

    # ==========================================
    # DOWNLOAD PAYMENT REPORTS
    # ==========================================

    st.markdown("---")
    st.subheader("📥 Download Payment Reports")

    payment_method_report = pd.read_csv(
        DATA_DIR / "DATAWISE_Payment_Method_Analysis.csv"
    )

    installment_report = pd.read_csv(
        DATA_DIR / "DATAWISE_Installment_Analysis.csv"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="Download Payment Method Report",
            data=payment_method_report.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="DATAWISE_Payment_Method_Analysis.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:
        st.download_button(
            label="Download Installment Report",
            data=installment_report.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="DATAWISE_Installment_Analysis.csv",
            mime="text/csv",
            use_container_width=True
        )
# ==========================================
# 13. DELIVERY INTELLIGENCE
# ==========================================

elif page == "Delivery Intelligence":

    st.subheader("Delivery Performance Analysis")

    if not delivery_data.empty:

        def get_delivery_kpi(metric):

            result = delivery_data.loc[
                delivery_data["Metric"] == metric,
                "Value"
            ]

            return result.iloc[0] if not result.empty else 0

        total_delivered = get_delivery_kpi(
            "Total Delivered Orders"
        )

        avg_delay = get_delivery_kpi(
            "Average Delivery Delay (Days)"
        )

        late_rate = get_delivery_kpi(
            "Late Delivery Rate (%)"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Delivered Orders", f"{total_delivered:,.0f}")
        col2.metric("Average Delay", f"{avg_delay:.2f} Days")
        col3.metric("Late Delivery Rate", f"{late_rate:.2f}%")

        st.markdown("---")
        st.subheader("On-Time vs Late Deliveries")

        delivery_counts = delivery_data[
            delivery_data["Metric"].isin([
                "On-Time / Early Deliveries",
                "Late Deliveries"
            ])
        ]

        fig = px.bar(
            delivery_counts,
            x="Metric",
            y="Value",
            color="Metric",
            text_auto=".2s"
        )

        fig.update_layout(
            template="plotly_dark",
            height=450,
            showlegend=False
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            delivery_data,
            use_container_width=True,
            hide_index=True
        )


# ==========================================
# 14. DATA TRUST
# ==========================================

elif page == "Data Trust":

    st.subheader("Data Quality & Trust Analysis")

    if not quality_data.empty:

        total_datasets = len(quality_data)

        avg_quality = quality_data[
            "Data_Quality_Score"
        ].mean()

        total_issues = quality_data[
            "Issue_Count"
        ].sum()

        col1, col2, col3 = st.columns(3)

        col1.metric("Datasets Audited", f"{total_datasets:,.0f}")
        col2.metric("Average Quality Score", f"{avg_quality:.2f}%")
        col3.metric("Total Validation Issues", f"{total_issues:,.0f}")

        st.markdown("---")
        st.subheader("Dataset-wise Quality Score")

        fig = px.bar(
            quality_data.sort_values(
                "Data_Quality_Score"
            ),
            x="Data_Quality_Score",
            y="Dataset",
            orientation="h",
            color="Data_Quality_Score",
            text_auto=".2f"
        )

        fig.update_layout(
            template="plotly_dark",
            height=550
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Data Quality Details")

        st.dataframe(
            quality_data.sort_values(
                "Data_Quality_Score",
                ascending=False
            ),
            use_container_width=True,
            hide_index=True
        )
    # ==========================================
    # DOWNLOAD DATA QUALITY REPORTS
    # ==========================================

    st.markdown("---")
    st.subheader("📥 Download Data Quality Reports")

    col1, col2 = st.columns(2)

    quality_recommendations = pd.read_csv(
        DATA_DIR / "DATAWISE_Data_Quality_Recommendations.csv"
    )

    with col1:
        st.download_button(
            label="Download Quality Score Report",
            data=quality_data.to_csv(index=False).encode("utf-8"),
            file_name="DATAWISE_Data_Quality_Score.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:
        st.download_button(
            label="Download Recommendations Report",
            data=quality_recommendations.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="DATAWISE_Data_Quality_Recommendations.csv",
            mime="text/csv",
            use_container_width=True
        )        

    # DOWNLOAD DATA QUALITY REPORTS
    st.markdown("---")
    st.subheader("📥 Download Data Quality Reports")

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="Download Data Quality Score",
            data=quality_data.to_csv(index=False).encode("utf-8"),
            file_name="DATAWISE_Data_Quality_Score.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:
        recommendations = pd.read_csv(
            DATA_DIR / "DATAWISE_Data_Quality_Recommendations.csv"
        )

        st.download_button(
            label="Download Quality Recommendations",
            data=recommendations.to_csv(index=False).encode("utf-8"),
            file_name="DATAWISE_Data_Quality_Recommendations.csv",
            mime="text/csv",
            use_container_width=True
        )
# ==========================================
# 15. FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center;color:#94A3B8;padding:15px;">
        DATAWISE 360 | Business Intelligence & Data Trust Platform
        <br>
        Built with Python, Pandas, Plotly & Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
