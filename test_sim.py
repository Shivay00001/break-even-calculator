#!/usr/bin/env python3
"""Sim tests for break-even-calculator (no server). Run: python3 test_sim.py"""
import sys

import break_even_engine

PASSED = 0
FAILED = []


def check(name, cond, extra=""):
    global PASSED
    if cond:
        PASSED += 1
    else:
        FAILED.append("%s %s" % (name, extra))


def main():
    # acceptance: fixed 50000, price 500, var 300 -> contrib 200, 250 units, Rs 125000
    r = break_even_engine.build(break_even_engine.parse_inputs(
        {"fixed_cost": 50000, "unit_price": 500, "unit_variable_cost": 300}))
    check("contrib 200", r["contribution_margin_per_unit"] == 200)
    check("ratio 0.4", abs(r["contribution_margin_ratio"] - 0.4) < 1e-9)
    check("units 250", r["break_even_units"] == 250, str(r["break_even_units"]))
    check("revenue 125000", r["break_even_revenue"] == 125000)
    check("revenue exact 125000", r["break_even_revenue_exact"] == 125000)
    # fractional units round UP: fixed 10000, contrib 300 -> 33.33 -> 34 units, revenue 34*500=17000
    r = break_even_engine.build(break_even_engine.parse_inputs(
        {"fixed_cost": 10000, "unit_price": 500, "unit_variable_cost": 200}))
    check("ceil 34 units", r["break_even_units"] == 34, str(r["break_even_units"]))
    check("ceil revenue 17000", r["break_even_revenue"] == 17000)
    check("exact 33.33", abs(r["break_even_units_exact"] - 33.33) < 0.01)
    # target profit 20000 on first case -> (50000+20000)/200 = 350 units
    r = break_even_engine.build(break_even_engine.parse_inputs(
        {"fixed_cost": 50000, "unit_price": 500, "unit_variable_cost": 300,
         "target_profit": 20000}))
    check("target 350 units", r["target_units"] == 350)
    check("target revenue 175000", r["target_revenue"] == 175000)
    # zero fixed cost -> 0 units
    r = break_even_engine.build(break_even_engine.parse_inputs(
        {"fixed_cost": 0, "unit_price": 100, "unit_variable_cost": 40}))
    check("zero fixed -> 0 units", r["break_even_units"] == 0)
    # zero / negative contribution margin is an ERROR, not a number
    for bad, why in [
        ({"fixed_cost": 1000, "unit_price": 300, "unit_variable_cost": 300}, "price == var cost"),
        ({"fixed_cost": 1000, "unit_price": 200, "unit_variable_cost": 300}, "price < var cost"),
        ({"fixed_cost": -1, "unit_price": 100, "unit_variable_cost": 10}, "negative fixed"),
        ({"fixed_cost": 1000, "unit_price": 0, "unit_variable_cost": 10}, "zero price"),
        ({"fixed_cost": 1000, "unit_price": 100, "unit_variable_cost": -5}, "negative var cost"),
        ("not a dict", "non-dict payload"),
    ]:
        try:
            break_even_engine.parse_inputs(bad)
            check("reject: " + why, False, "no ValueError")
        except ValueError:
            check("reject: " + why, True)
    md = break_even_engine.export_text(r, "md")
    check("export md has units", "0 units" in md)
    print("%d passed, %d failed" % (PASSED, len(FAILED)))
    for f in FAILED:
        print("FAIL:", f)
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
