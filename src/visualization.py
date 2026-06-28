import matplotlib.pyplot as plt

def plot(b, i):
    plt.figure()
    plt.hist(b, alpha=0.5, label="baseline")
    plt.hist(i, alpha=0.5, label="ikbo")
    plt.legend()
    plt.savefig("outputs/plot.png")