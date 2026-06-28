import numpy as np

def baseline_score(agencies, items, suppliers, edges):
    out = []
    for _, r in edges.iterrows():
        out.append(
            agencies.loc[r.agency_id, "budget_pressure"]
            + items.loc[r.item_id, "criticality"]
            + suppliers.loc[r.supplier_id, "reliability"]
            - suppliers.loc[r.supplier_id, "risk_base"]
        )
    return np.array(out)