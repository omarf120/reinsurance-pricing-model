import matplotlib.pyplot as plt
import math
import numpy as np

def plot_hist(*arrays, titles=None, bins="auto", main_title=None) -> tuple:
    """
    Plot histograms for one or more arrays.
    Args:
        *arrays (np.ndarray) : Arrays to plot.
        titles (list[str])   : List of titles. (Default: None)
        bins (str/int)       : Bin parameter. (Default: "auto").
        main_title (str)     : Title of all subplots. (Default: None)
    Returns:
        tuple: A tuple containing:
            - fig (matplotlib.figure.Figure)          : The created figure object.
            - ax (matplotlib.axes.Axes or np.ndarray) : The axes object(s) for the subplot(s).
    """
    num_plots = len(arrays)
    cols = min(3, num_plots)
    rows = math.ceil(num_plots / cols)

    fig, ax = plt.subplots(rows, cols, figsize=(cols * 6, rows * 5))

    if num_plots == 1:
        ax.hist(arrays[0], bins=bins)
        ax.set_xlabel("Value")
        ax.set_ylabel("Frequency")
        if titles:
            ax.set_title(titles[0])
    else:
        ax = np.array(ax).flatten()
        for i, arr in enumerate(arrays):
            ax[i].hist(arr, bins=bins)
            ax[i].set_xlabel("Value")
            ax[i].set_ylabel("Frequency")
            if titles and i < len(titles):
                ax[i].set_title(titles[i])
        for j in range(num_plots, len(ax)):
            ax[j].set_visible(False)

    if main_title:
        fig.suptitle(main_title)

    plt.tight_layout(rect=(0, 0, 1, 0.95))
    return fig, ax