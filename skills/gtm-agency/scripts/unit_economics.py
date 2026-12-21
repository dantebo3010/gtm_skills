#!/usr/bin/env python3
"""Unit economics calculator for Role 1 & Role 6: LTGP:CAC, 30-day payback, reverse funnel, +20% pricing ladder."""

from __future__ import annotations

import argparse
import json
import math
import sys


def calc_ltgp_cac(
    price_monthly: float,
    cogs_monthly: float,
    avg_lifetime_months: float,
    cac: float,
    upfront_fee: float = 0.0,
    upfront_cogs: float = 0.0,
) -> dict:
    if cac <= 0:
        raise ValueError("CAC must be greater than 0.")
    if price_monthly < 0 or avg_lifetime_months <= 0:
        raise ValueError("Price must be >= 0 and avg_lifetime_months > 0.")

    monthly_gp = price_monthly - cogs_monthly
    upfront_gp = upfront_fee - upfront_cogs
    total_revenue = upfront_fee + (price_monthly * avg_lifetime_months)
    ltgp = upfront_gp + (monthly_gp * avg_lifetime_months)
    gross_margin_pct = (ltgp / total_revenue * 100.0) if total_revenue > 0 else 0.0
    ltgp_to_cac = ltgp / cac

    month_1_gp = upfront_gp + monthly_gp
    month_1_payback_multiple = month_1_gp / cac

    if month_1_gp >= cac:
        payback_months = round(cac / month_1_gp, 2) if month_1_gp > 0 else float("inf")
    elif monthly_gp > 0:
        remaining = cac - upfront_gp
        payback_months = round(remaining / monthly_gp, 2)
    else:
        payback_months = None

    healthy_ratio = ltgp_to_cac >= 3.0
    payback_30d = month_1_gp >= cac
    payback_2x_m1 = month_1_gp >= (2.0 * cac)

    alerts: list[str] = []
    if not healthy_ratio:
        alerts.append("LTGP:CAC is below 3:1 minimum. Raise price, cut COGS, increase retention, or lower CAC.")
    if not payback_30d:
        needed_upfront = round(max(0.0, cac - month_1_gp), 2)
        alerts.append(
            f"30-day CAC payback not met. Add ~${needed_upfront} in Month-1 gross profit (upfront fee or annual prepay)."
        )
    if ltgp_to_cac >= 10.0 and payback_30d:
        alerts.append("High-margin scaling window (>=10:1 LTGP:CAC with <=30d payback): scale primary channel aggressively.")

    return {
        "total_ltv_revenue": round(total_revenue, 2),
        "ltgp": round(ltgp, 2),
        "gross_margin_pct": round(gross_margin_pct, 2),
        "cac": round(cac, 2),
        "ltgp_to_cac_ratio": round(ltgp_to_cac, 2),
        "month_1_gross_profit": round(month_1_gp, 2),
        "month_1_payback_multiple": round(month_1_payback_multiple, 2),
        "estimated_payback_months": payback_months,
        "meets_3_to_1_minimum": healthy_ratio,
        "meets_30_day_payback": payback_30d,
        "meets_2x_month_1_golden_rule": payback_2x_m1,
        "alerts": alerts,
    }


def calc_reverse_funnel(
    target_customers: int,
    visitor_to_optin: float,
    optin_to_sql: float,
    sql_to_close: float,
    cost_per_visitor: float = 0.0,
) -> dict:
    for name, rate in [
        ("visitor_to_optin", visitor_to_optin),
        ("optin_to_sql", optin_to_sql),
        ("sql_to_close", sql_to_close),
    ]:
        if not (0.0 < rate <= 1.0):
            raise ValueError(f"{name} must be a decimal between 0 and 1 (e.g., 0.15 for 15%).")

    required_sqls = math.ceil(target_customers / sql_to_close)
    required_optins = math.ceil(required_sqls / optin_to_sql)
    required_visitors = math.ceil(required_optins / visitor_to_optin)
    est_spend = round(required_visitors * cost_per_visitor, 2)
    implied_cac = round(est_spend / target_customers, 2) if target_customers > 0 and cost_per_visitor > 0 else None

    return {
        "target_customers": target_customers,
        "conversion_rates": {
            "visitor_to_optin": visitor_to_optin,
            "optin_to_sql": optin_to_sql,
            "sql_to_close": sql_to_close,
            "overall_visitor_to_customer": round(visitor_to_optin * optin_to_sql * sql_to_close, 6),
        },
        "required_volume": {
            "visitors": required_visitors,
            "optins": required_optins,
            "qualified_sqls": required_sqls,
            "customers": target_customers,
        },
        "estimated_media_spend": est_spend if cost_per_visitor > 0 else None,
        "implied_cac": implied_cac,
    }


def calc_pricing_ladder(
    base_price: float,
    step_pct: float = 0.20,
    customers_per_tier: int = 5,
    tiers: int = 6,
) -> dict:
    if base_price <= 0 or customers_per_tier <= 0 or tiers <= 0:
        raise ValueError("base_price, customers_per_tier, and tiers must be > 0.")

    ladder = []
    cumulative_customers = 0
    cumulative_revenue = 0.0
    current_price = base_price

    for tier in range(1, tiers + 1):
        start_c = cumulative_customers + 1
        end_c = cumulative_customers + customers_per_tier
        tier_rev = current_price * customers_per_tier
        cumulative_customers = end_c
        cumulative_revenue += tier_rev
        ladder.append(
            {
                "tier": tier,
                "customer_cohort": f"{start_c}-{end_c}",
                "unit_price": round(current_price, 2),
                "cohort_revenue": round(tier_rev, 2),
                "cumulative_revenue": round(cumulative_revenue, 2),
            }
        )
        current_price *= 1.0 + step_pct

    return {
        "base_price": round(base_price, 2),
        "step_pct": step_pct,
        "customers_per_tier": customers_per_tier,
        "total_customers_modeled": cumulative_customers,
        "total_revenue_modeled": round(cumulative_revenue, 2),
        "ladder": ladder,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="0-to-1,000 GTM Unit Economics Calculator.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("ltgp-cac", help="Calculate LTGP:CAC and 30-day / 2x payback.")
    p1.add_argument("--price-monthly", type=float, required=True)
    p1.add_argument("--cogs-monthly", type=float, default=0.0)
    p1.add_argument("--lifetime-months", type=float, required=True)
    p1.add_argument("--cac", type=float, required=True)
    p1.add_argument("--upfront-fee", type=float, default=0.0)
    p1.add_argument("--upfront-cogs", type=float, default=0.0)

    p2 = sub.add_parser("reverse-funnel", help="Reverse-engineer required top-of-funnel volume.")
    p2.add_argument("--target-customers", type=int, required=True)
    p2.add_argument("--visitor-to-optin", type=float, required=True)
    p2.add_argument("--optin-to-sql", type=float, required=True)
    p2.add_argument("--sql-to-close", type=float, required=True)
    p2.add_argument("--cost-per-visitor", type=float, default=0.0)

    p3 = sub.add_parser("pricing-ladder", help="Generate +20% every 5 customers pricing ladder.")
    p3.add_argument("--base-price", type=float, required=True)
    p3.add_argument("--step-pct", type=float, default=0.20)
    p3.add_argument("--customers-per-tier", type=int, default=5)
    p3.add_argument("--tiers", type=int, default=6)

    args = parser.parse_args(argv)

    if args.cmd == "ltgp-cac":
        out = calc_ltgp_cac(
            price_monthly=args.price_monthly,
            cogs_monthly=args.cogs_monthly,
            avg_lifetime_months=args.lifetime_months,
            cac=args.cac,
            upfront_fee=args.upfront_fee,
            upfront_cogs=args.upfront_cogs,
        )
    elif args.cmd == "reverse-funnel":
        out = calc_reverse_funnel(
            target_customers=args.target_customers,
            visitor_to_optin=args.visitor_to_optin,
            optin_to_sql=args.optin_to_sql,
            sql_to_close=args.sql_to_close,
            cost_per_visitor=args.cost_per_visitor,
        )
    else:
        out = calc_pricing_ladder(
            base_price=args.base_price,
            step_pct=args.step_pct,
            customers_per_tier=args.customers_per_tier,
            tiers=args.tiers,
        )

    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
