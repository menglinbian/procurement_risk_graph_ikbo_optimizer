import numpy as np

def ikbo_score(agencies, items, suppliers, edges):
    a = agencies["budget_pressure"].to_numpy()[edges["agency_id"].to_numpy()]
    i = items["criticality"].to_numpy()[edges["item_id"].to_numpy()]
    s = suppliers["reliability"].to_numpy()[edges["supplier_id"].to_numpy()]
    r = suppliers["risk_base"].to_numpy()[edges["supplier_id"].to_numpy()]
    return a + i + s - r