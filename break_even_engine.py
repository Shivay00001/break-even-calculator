#!/usr/bin/env python3
"""Break-Even Calculator — free-ai-apps #31.

Verified formulas (see README for sources):
  Contribution margin per unit = unit price - unit variable cost
  Break-even units  = fixed cost / contribution margin per unit
  Contribution margin ratio = contribution margin / unit price
  Break-even revenue = fixed cost / contribution margin ratio
Units are rounded UP (ceil) — you cannot sell part of a unit, and
break-even is the first whole unit at which you no longer lose money.
A zero or negative contribution margin is an ERROR, never a number:
the business never breaks even at that price/cost.
"""
import math


def _num(value, field, minimum=None, exclusive_minimum=None):
    try:
        n = float(value)
    except (TypeError, ValueError):
        raise ValueError("%s must be a number" % field)
    if n != n or n in (float("inf"), float("-inf")):
        raise ValueError("%s must be a finite number" % field)
    if minimum is not None and n < minimum:
        raise ValueError("%s must be >= %s" % (field, minimum))
    if exclusive_minimum is not None and n <= exclusive_minimum:
        raise ValueError("%s must be > %s" % (field, exclusive_minimum))
    return n


def parse_inputs(payload):
    if not isinstance(payload, dict):
        raise ValueError("payload must be an object")
    fixed = _num(payload.get("fixed_cost"), "fixed_cost", minimum=0)
    price = _num(payload.get("unit_price"), "unit_price", exclusive_minimum=0)
    var = _num(payload.get("unit_variable_cost"), "unit_variable_cost", minimum=0)
    target = payload.get("target_profit", 0)
    if target is None or target == "":
        target = 0
    target = _num(target, "target_profit", minimum=0)
    contrib = price - var
    if contrib <= 0:
        raise ValueError(
            "contribution margin is Rs %.2f (price Rs %.2f - variable cost Rs %.2f): "
            "price must be above variable cost, otherwise the business never breaks even"
            % (contrib, price, var))
    return {"fixed_cost": fixed, "unit_price": price,
            "unit_variable_cost": var, "target_profit": target}


def build(inp):
    fixed = inp["fixed_cost"]
    price = inp["unit_price"]
    var = inp["unit_variable_cost"]
    target = inp["target_profit"]
    contrib = price - var
    ratio = contrib / price
    be_exact = fixed / contrib if fixed > 0 else 0.0
    be_units = math.ceil(be_exact) if fixed > 0 else 0
    be_revenue_exact = fixed / ratio if fixed > 0 else 0.0
    be_revenue = round(be_units * price, 2)
    target_units_exact = (fixed + target) / contrib
    target_units = math.ceil(target_units_exact)
    return {
        "title": "Break-even: %d units / Rs %s revenue"
                 % (be_units, _inr(be_revenue)),
        "inputs": {"fixed_cost": fixed, "unit_price": price,
                   "unit_variable_cost": var, "target_profit": target},
        "contribution_margin_per_unit": round(contrib, 2),
        "contribution_margin_ratio": round(ratio, 4),
        "break_even_units_exact": round(be_exact, 2),
        "break_even_units": be_units,
        "break_even_revenue_exact": round(be_revenue_exact, 2),
        "break_even_revenue": be_revenue,
        "target_profit": round(target, 2),
        "target_units_exact": round(target_units_exact, 2),
        "target_units": target_units,
        "target_revenue": round(target_units * price, 2),
        "breakdown": [
            "Contribution margin per unit = Rs %s - Rs %s = Rs %s"
            % (_inr(price), _inr(var), _inr(contrib)),
            "Contribution margin ratio = Rs %s / Rs %s = %.1f%%"
            % (_inr(contrib), _inr(price), ratio * 100),
            "Break-even units = Rs %s / Rs %s = %.2f -> %d units (rounded up)"
            % (_inr(fixed), _inr(contrib), be_exact, be_units),
            "Break-even revenue = Rs %s / %.4f = Rs %s (exact); %d units x Rs %s = Rs %s"
            % (_inr(fixed), ratio, _inr(be_revenue_exact), be_units,
               _inr(price), _inr(be_revenue)),
            "To earn Rs %s profit: %d units (Rs %s revenue)"
            % (_inr(target), target_units, _inr(target_units * price)),
        ],
        "footnotes": [
            "Units are rounded up: you cannot sell part of a unit.",
            "Fixed cost is for the period you entered (e.g. one month) — use the same period for all figures.",
            "This is cost-volume-profit arithmetic on your own figures, not business advice.",
        ],
    }


def _inr(n):
    return "{:,.2f}".format(n)


def export_text(result, fmt):
    lines = [("# " if fmt == "md" else "") + result["title"], ""]
    for b in result["breakdown"]:
        lines.append(("- " if fmt == "md" else "") + b)
    lines.append("")
    for f in result["footnotes"]:
        lines.append(("- " if fmt == "md" else "") + f)
    return "\n".join(lines) + "\n"
