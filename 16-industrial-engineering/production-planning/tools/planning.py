#!/usr/bin/env python3
"""Inventory planning: EOQ, safety stock and reorder point.

Usage:
  planning.py eoq --demand 10000 --order-cost 50 --holding 2
  planning.py safety --demand-sd 8 --lead-days 5 --service 0.95
  planning.py rop --daily-demand 40 --lead-days 5 --demand-sd 8 --service 0.95

EOQ = sqrt(2DS/H). Safety stock = z × σ_d × sqrt(L), where z is the standard
normal quantile for the service level. Reorder point = d×L + safety stock.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from statistics import NormalDist


class PlanningError(ValueError):
    pass


def eoq(demand: float, order_cost: float, holding: float) -> dict:
    if demand <= 0 or order_cost <= 0 or holding <= 0:
        raise PlanningError("demand, order cost and holding cost must be positive")
    quantity = math.sqrt(2 * demand * order_cost / holding)
    orders = demand / quantity
    return {"eoq": quantity, "orders_per_year": orders,
            "cycle_days": 365 / orders,
            "annual_holding": quantity / 2 * holding,
            "annual_ordering": orders * order_cost}


def safety(demand_sd: float, lead_days: float, service: float) -> dict:
    if demand_sd < 0 or lead_days <= 0:
        raise PlanningError("demand SD must be non-negative and lead time positive")
    if not 0.5 < service < 1:
        raise PlanningError("service level must be in (0.5, 1)")
    z = NormalDist().inv_cdf(service)
    stock = z * demand_sd * math.sqrt(lead_days)
    return {"safety_stock": stock, "z": z, "service": service}


def rop(daily_demand: float, lead_days: float, demand_sd: float,
        service: float) -> dict:
    if daily_demand < 0 or lead_days <= 0:
        raise PlanningError("demand must be non-negative and lead time positive")
    s = safety(demand_sd, lead_days, service)
    point = daily_demand * lead_days + s["safety_stock"]
    return {"reorder_point": point, "lead_demand": daily_demand * lead_days,
            **s}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("eoq")
    p.add_argument("--demand", type=float, required=True)
    p.add_argument("--order-cost", type=float, required=True)
    p.add_argument("--holding", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("safety")
    p.add_argument("--demand-sd", type=float, required=True)
    p.add_argument("--lead-days", type=float, required=True)
    p.add_argument("--service", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("rop")
    p.add_argument("--daily-demand", type=float, required=True)
    p.add_argument("--lead-days", type=float, required=True)
    p.add_argument("--demand-sd", type=float, required=True)
    p.add_argument("--service", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "eoq":
            result = eoq(args.demand, args.order_cost, args.holding)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"EOQ {result['eoq']:.1f}  orders/year "
                  f"{result['orders_per_year']:.1f}  cycle "
                  f"{result['cycle_days']:.1f} days")
            return 0
        if args.cmd == "safety":
            result = safety(args.demand_sd, args.lead_days, args.service)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"safety stock {result['safety_stock']:.1f}  "
                  f"z {result['z']:.3f}")
            return 0
        result = rop(args.daily_demand, args.lead_days, args.demand_sd,
                     args.service)
    except PlanningError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"reorder point {result['reorder_point']:.1f}  "
          f"(lead demand {result['lead_demand']:.1f} + safety "
          f"{result['safety_stock']:.1f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
