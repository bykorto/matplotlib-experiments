import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_excel("001.xlsx",
                   sheet_name="subBrands",
                   header=None, skiprows=5, usecols="B:C", nrows=20)
df.columns = ['subbrands', 'values']

df['running_total'] = df['values'].cumsum()

fig, ax = plt.subplots(figsize=(12,10))

for x in range(len(df['values'])):
    if x == 0 or x == len(df) - 1:
        color = "#F9BC0B"
        left = 0
    elif df['values'][x] >= 0:
        color = 'green'
        left = df['running_total'][x] - df['values'][x]
    else:
        color = 'firebrick'
        left = df['running_total'][x] - df['values'][x]
    ax.barh(df['subbrands'][x], df['values'][x],
            left=left, color=color)
    ax.text(df['running_total'][x], df['subbrands'][x],
            f"{df['values'][x]:+.1f}",
            va='center', ha='right', fontsize=10,
            fontfamily='Arial')

ax.set(xlim=(200, 240))
ax.set_xlabel("Value in M")
ax.invert_yaxis()
plt.show()
