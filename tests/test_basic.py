from src.data_generator import generate_data
from src.model import ikbo_score

def test():
    ag,it,su,e = generate_data()
    r = ikbo_score(ag,it,su,e)
    assert len(r)==len(e)