import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("unicorns/Unicorn_Companies.csv")
df = df[["Company", "Valuation ($B)"]]
newDf = pd.DataFrame(columns=["Name","Price"])
index = 0
x_label = []
y_label = []
for value in df.itertuples(index=False):
    price = float(value[1].replace("$",""))
    newDf = pd.concat([newDf, pd.DataFrame({"Name": [value[0]], "Price": [price]})], ignore_index=True)

for value in newDf.itertuples():
    i = value[0]
    name = value[1]
    price = value[2]
    if i > 10:
        y_label[len(y_label) - 1] += price
    elif i == 10:
        x_label.append("Other")
        y_label.append(price)
    else:
        x_label.append(name)
        y_label.append(price)
        
        
print(x_label)
print(y_label)
colors = ["red", "orange", "yellow", "green", "blue", "purple", "gold", "black", "brown", "grey"]
plt.pie(y_label, labels=x_label,
                autopct="%1.1f%%",
                colors=colors,
                startangle=90)
plt.legend(x_label)
plt.show()