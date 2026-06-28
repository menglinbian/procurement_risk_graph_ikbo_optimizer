from src.data_generator import generate_data
from src.baseline import baseline_score
from src.model import ikbo_score
from src.evaluation import evaluate
from src.visualization import plot

def main():
    ag,it,su,edges = generate_data()
    b = baseline_score(ag,it,su,edges)
    i = ikbo_score(ag,it,su,edges)

    print(evaluate(b,i))
    plot(b,i)

if __name__ == "__main__":
    main()