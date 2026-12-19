def summarize_sales(records):
    totals = {}
    for rec in records:
        region = rec["region"].strip().upper() # +1 stripped +1 uppercased. -1 edge case miss
        amt = rec.get("amount")
        if amt is None or isinstance(amt, bool) or amt < 0: # -1 over complicated logic check. why not check for a str too. 
            continue
        totals[region] = round(totals.get(region, 0.0) + amt, 2)  # region will be overwritten -1, potential fail
    return totals

"""
"Write a Python function summarize_sales(records) that takes a list of dicts, each with "region" (str) and "amount" (int or float). Return a dict mapping each "region" (stripped and uppercased) to the total amount rounded to 2 decimal places. Ignore any record where "amount" is negative, None, or a boolean (True/False). Do not mutate records."

"""