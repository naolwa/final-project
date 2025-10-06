import pandas as pd
import matplotlib.pyplot as plt

def generate_analytics(df: pd.DataFrame) -> pd.DataFrame:
    # KPI calculations
    df["revenue"] = df["discounted_price"] * df["purchased_last_month"]
    df["discount_amount"] = df["original_price"] - df["discounted_price"]

    # Group KPIs by best seller status
    kpi_summary = df.groupby("is_best_seller").agg(
        total_revenue=("revenue", "sum"),
        avg_discount_pct=("discount_percentage", "mean"),
        avg_rating=("product_rating", "mean"),
        total_units_sold=("purchased_last_month", "sum"),
    )
    kpi_summary.reset_index(inplace=True)

    # Analyze patterns for high-rated products with low sales
    df = analyze_high_rating_low_sales(df)

    # Detect if certain suppliers are over-discounting
    df = detect_over_discounting_suppliers(df)

    # Additional patterns
    coupon_effect = df.groupby("has_coupon").agg(
        avg_units_sold=("purchased_last_month", "mean"),
        avg_discount_pct=("discount_percentage", "mean"),
    )
    coupon_effect.reset_index(inplace=True)

    # Combine or return core dataframes for dashboarding
    dashboard_data = {
        "kpi_summary": kpi_summary,
        "pattern_analysis": df,
        "coupon_effect": coupon_effect,
    }
    return dashboard_data


def analyze_high_rating_low_sales(df: pd.DataFrame) -> pd.DataFrame:
    """
    Identify products with high rating but low sales volume.

    This function adds an indicator column 'high_rating_low_sales' to the dataframe.
    """
    # Challenge1: Implement analyze_high_rating_low_sales to handle pattern detection
    # Fill here ...


def detect_over_discounting_suppliers(df: pd.DataFrame) -> pd.DataFrame:
    """
    Detect suppliers or supplier-related indicators that apply excessive discounts.

    This function adds an indicator column 'over_discounting_supplier' to the dataframe based on discount thresholds.
    """
    # Challenge2: Implement detect_over_discounting_suppliers to identify over-discounting
def detect_over_discounting_suppliers(df: pd.DataFrame) -> pd.DataFrame:
    """
    Detect suppliers or supplier-related indicators that apply excessive discounts.

    This function adds an indicator column 'over_discounting_supplier' to the dataframe based on discount thresholds.
    """
    # Define what is considered "over-discounting" (e.g., average discount > 40%)
    OVER_DISCOUNT_THRESHOLD = 0.4  # 40%

    # Ensure discount_percentage column exists
    if "discount_percentage" not in df.columns:
        df["discount_percentage"] = (df["original_price"] - df["discounted_price"]) / df["original_price"]

    # Calculate average discount per supplier
    avg_discount_by_supplier = df.groupby("supplier_id")["discount_percentage"].mean()

    # Find suppliers with average discount above the threshold
    over_discounting_suppliers = avg_discount_by_supplier[avg_discount_by_supplier > OVER_DISCOUNT_THRESHOLD].index

    # Mark products from over-discounting suppliers
    df["over_discounting_supplier"] = df["supplier_id"].isin(over_discounting_suppliers)

    return df
