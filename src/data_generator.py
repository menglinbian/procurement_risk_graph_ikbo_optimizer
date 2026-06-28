import numpy as np
import pandas as pd

def generate_data(n_agencies=120, n_items=200, n_suppliers=350, seed=42):
    rng = np.random.default_rng(seed)

    agencies = pd.DataFrame({
        "agency_id": range(n_agencies),
        "budget_pressure": rng.random(n_agencies),
        "urgency": rng.random(n_agencies)
    })

    items = pd.DataFrame({
        "item_id": range(n_items),
        "criticality": rng.random(n_items)
    })

    suppliers = pd.DataFrame({
        "supplier_id": range(n_suppliers),
        "risk_base": rng.random(n_suppliers),
        "reliability": rng.random(n_suppliers)
    })

    edges = []
    for a in range(n_agencies):
        for _ in range(40):
            edges.append((a, rng.integers(n_items), rng.integers(n_suppliers)))

    edges = pd.DataFrame(edges, columns=["agency_id","item_id","supplier_id"])
    return agencies, items, suppliers, edges