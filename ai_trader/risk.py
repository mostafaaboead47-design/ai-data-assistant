def position_size(cash, entry, stop, risk_pct=1.0):

    if cash <= 0:
        return 0.0

    if entry <= 0 or stop <= 0 or entry == stop:
        return 0.0

    # Maximum allowed loss
    risk_amount = cash * (risk_pct / 100)

    # Risk per unit
    per_unit_risk = abs(entry - stop)

    # Calculate position size
    units = risk_amount / per_unit_risk

    return max(0.0, units)
  
