def summarize_sales(records):
    totals = {}
    for rec in records:
        amt = rec.get("amount")
        if amt is None or isinstance(amt, bool) or amt < 0:
            continue
        region = rec["region"].strip().upper()
        totals[region] = totals.get(region, 0.0) + amt
    return {k: round(v, 2) for k, v in totals.items()}


"""
"Write a Python function summarize_sales(records) that takes a list of dicts, each with "region" (str) and "amount" (int or float). Return a dict mapping each "region" (stripped and uppercased) to the total amount rounded to 2 decimal places. Ignore any record where "amount" is negative, None, or a boolean (True/False). Do not mutate records."

"""