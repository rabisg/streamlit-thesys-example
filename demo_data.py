"""
Demo data for Thesys Streamlit component examples.
This file contains a comprehensive sample dataset for visualization examples.
"""

from datetime import datetime, timedelta
import random
import pandas as pd


def get_comprehensive_business_data():
    """
    Returns a large, comprehensive business dataset with multiple dimensions
    suitable for various types of visualizations and analysis.

    Dataset includes:
    - Sales data across multiple regions, products, and time periods
    - Customer demographics and behavior
    - Employee performance metrics
    - Financial indicators
    - Marketing campaign performance
    """

    # Generate data for 2 years (24 months)
    base_date = datetime(2022, 1, 1)

    # Define base data structures
    regions = [
        "North America",
        "Europe",
        "Asia Pacific",
        "Latin America",
        "Middle East & Africa",
    ]
    product_categories = ["Software", "Hardware", "Services", "Consulting", "Support"]
    customer_segments = ["Enterprise", "Mid-Market", "SMB", "Startup"]
    sales_channels = ["Direct", "Partner", "Online", "Retail"]
    departments = [
        "Engineering",
        "Sales",
        "Marketing",
        "HR",
        "Finance",
        "Operations",
        "Customer Success",
    ]

    data = []
    record_id = 1

    # Generate comprehensive but smaller dataset
    for month_offset in range(6):  # 6 months of data instead of 24
        current_date = base_date + timedelta(days=month_offset * 30)

        for region in regions[:3]:  # Only 3 regions instead of 5
            for category in product_categories[
                :3
            ]:  # Only 3 product categories instead of 5
                for segment in customer_segments[
                    :2
                ]:  # Only 2 customer segments instead of 4
                    for channel in sales_channels[
                        :2
                    ]:  # Only 2 sales channels instead of 4
                        # Create seasonal and growth trends
                        seasonal_factor = 1 + 0.3 * (month_offset % 12) / 12
                        growth_factor = 1 + (month_offset * 0.02)  # 2% monthly growth
                        region_factor = {
                            "North America": 1.5,
                            "Europe": 1.2,
                            "Asia Pacific": 1.8,
                            "Latin America": 0.8,
                            "Middle East & Africa": 0.6,
                        }[region]
                        category_factor = {
                            "Software": 1.4,
                            "Hardware": 0.9,
                            "Services": 1.1,
                            "Consulting": 1.3,
                            "Support": 0.7,
                        }[category]

                        base_revenue = (
                            random.uniform(10000, 50000)
                            * seasonal_factor
                            * growth_factor
                            * region_factor
                            * category_factor
                        )

                        record = {
                            "Record_ID": record_id,
                            "Date": current_date.strftime("%Y-%m-%d"),
                            "Year": current_date.year,
                            "Month": current_date.strftime("%B"),
                            "Quarter": f"Q{(current_date.month - 1) // 3 + 1}",
                            # Geographic data
                            "Region": region,
                            "Country": {
                                "North America": random.choice(
                                    ["USA", "Canada", "Mexico"]
                                ),
                                "Europe": random.choice(
                                    ["UK", "Germany", "France", "Spain", "Italy"]
                                ),
                                "Asia Pacific": random.choice(
                                    [
                                        "Japan",
                                        "Australia",
                                        "Singapore",
                                        "South Korea",
                                        "India",
                                    ]
                                ),
                                "Latin America": random.choice(
                                    ["Brazil", "Argentina", "Chile", "Colombia"]
                                ),
                                "Middle East & Africa": random.choice(
                                    ["UAE", "Saudi Arabia", "South Africa", "Egypt"]
                                ),
                            }[region],
                            # Product data
                            "Product_Category": category,
                            "Product_Name": f"{category} {random.choice(['Pro', 'Standard', 'Enterprise', 'Basic'])}",
                            # Customer data
                            "Customer_Segment": segment,
                            "Customer_ID": f"CUST_{record_id:06d}",
                            "Sales_Channel": channel,
                            # Financial metrics
                            "Revenue": round(base_revenue, 2),
                            "Cost_of_Goods_Sold": round(
                                base_revenue * random.uniform(0.3, 0.6), 2
                            ),
                            "Gross_Profit": round(
                                base_revenue * random.uniform(0.4, 0.7), 2
                            ),
                            "Operating_Expenses": round(
                                base_revenue * random.uniform(0.2, 0.4), 2
                            ),
                            "Net_Profit": round(
                                base_revenue * random.uniform(0.1, 0.3), 2
                            ),
                            # Sales metrics
                            "Units_Sold": random.randint(1, 100),
                            "Average_Deal_Size": round(
                                base_revenue / random.randint(1, 20), 2
                            ),
                            "Sales_Rep_ID": f"REP_{random.randint(1, 50):03d}",
                            "Sales_Rep_Performance": round(random.uniform(0.7, 1.3), 2),
                            # Customer metrics
                            "Customer_Satisfaction": round(random.uniform(3.0, 5.0), 1),
                            "Net_Promoter_Score": random.randint(-100, 100),
                            "Customer_Lifetime_Value": round(
                                random.uniform(5000, 50000), 2
                            ),
                            "Churn_Risk": random.choice(["Low", "Medium", "High"]),
                            # Marketing metrics
                            "Marketing_Spend": round(
                                base_revenue * random.uniform(0.05, 0.15), 2
                            ),
                            "Lead_Source": random.choice(
                                [
                                    "Organic",
                                    "Paid Search",
                                    "Social Media",
                                    "Email",
                                    "Referral",
                                    "Event",
                                ]
                            ),
                            "Campaign_ID": f"CAMP_{random.randint(1, 20):03d}",
                            "Conversion_Rate": round(random.uniform(0.01, 0.1), 3),
                            # Operational metrics
                            "Employee_Count": random.randint(10, 500),
                            "Department": random.choice(departments),
                            "Employee_Satisfaction": round(random.uniform(3.0, 5.0), 1),
                            "Training_Hours": random.randint(0, 40),
                            "Productivity_Score": round(random.uniform(0.7, 1.3), 2),
                            # Technology metrics
                            "Website_Visitors": random.randint(1000, 50000),
                            "Page_Views": random.randint(2000, 100000),
                            "Bounce_Rate": round(random.uniform(0.2, 0.8), 3),
                            "Session_Duration": round(random.uniform(1, 10), 1),
                            # Risk and compliance
                            "Risk_Score": round(random.uniform(0.1, 1.0), 2),
                            "Compliance_Status": random.choice(
                                ["Compliant", "Warning", "Non-Compliant"]
                            ),
                            "Security_Incidents": random.randint(0, 5),
                            # Additional dimensions for analysis
                            "Market_Size": random.choice(["Large", "Medium", "Small"]),
                            "Competition_Level": random.choice(
                                ["High", "Medium", "Low"]
                            ),
                            "Economic_Indicator": round(random.uniform(0.8, 1.2), 2),
                            "Weather_Impact": (
                                round(random.uniform(0.9, 1.1), 2)
                                if category == "Hardware"
                                else 1.0
                            ),
                        }

                        data.append(record)
                        record_id += 1

    return data


# Convert to pandas DataFrame for better compatibility with visualization tools
def get_comprehensive_dataframe():
    """Returns the comprehensive business dataset as a pandas DataFrame."""
    data = get_comprehensive_business_data()
    return pd.DataFrame(data)


# Single large dataset as DataFrame
COMPREHENSIVE_BUSINESS_DATAFRAME = get_comprehensive_dataframe()

# Default user message for chat tab
DEFAULT_USER_MESSAGE = "Show me statistics for population growth in the US versus the world for the last 100 years"
