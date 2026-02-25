import matplotlib.pyplot as plt
import pandas as pd

def genGraph(cols, numRows, x_min, x_max):
    df = pd.read_excel("Graphs.xlsx",
                    sheet_name="sheet",
                    header=None, skiprows=5, usecols=cols, nrows=numRows)
    df.columns = ['subbrands', 'values']

    df['running_total'] = df['values'].cumsum()

    fig, ax = plt.subplots(figsize=(8,10))

    for x in range(len(df['values'])):
        if x == 0 or x == len(df) - 1:
            color = "#F9BC0B"
            left = 0
            x_pos = df['values'][x]
            fontweight = 'bold'
        elif df['values'][x] >= 0:
            color = 'green'
            left = df['running_total'][x] - df['values'][x]
            x_pos = df['running_total'][x]
            fontweight = 'normal'
        else:
            color = 'firebrick'
            left = df['running_total'][x] - df['values'][x]
            x_pos = left
            fontweight = 'normal'
        ax.barh(df['subbrands'][x], df['values'][x],
                left=left, color=color)
        ax.text(x_pos, 
                df['subbrands'][x], f"{df['values'][x]:.1f}",
                va='center', ha='left', fontsize=10,
                fontweight=fontweight)

    ax.set(xlim=(x_min, x_max))
    ax.invert_yaxis()
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    plt.show()

genGraph("B:C", 20, 190, 240)
genGraph("E:F", 20, 320, 400)
genGraph("I:J", 14, 100, 150)
genGraph("T:U", 13, 100, 150)
