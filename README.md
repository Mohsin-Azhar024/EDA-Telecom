# Telecom Churn: Exploratory Data Analysis

![Telecom Churn: Exploratory Data Analysis](Gemini_Generated_Image_ab85dfcdba7e1e60.jpeg)

A practice script that explores a telecom customer data set with pandas and asks which customers leave their provider (churn). It follows the first article ("Topic 1") of a Kaggle series on exploratory data analysis, as named in the script.

## How it works

The script loads the customer data into a pandas DataFrame and, as saved, runs two analyses:

1. **International plan:** a cross table (`pd.crosstab`) of churn and international plan
2. **Service calls:** a new column marks customers with more than three service calls, and a Seaborn count plot compares their churn with all others

The other examples are commented out as study notes. Remove the `#` to run them:

- Inspecting, sorting, filtering and indexing data (`describe`, `sort_values`, `loc`, `iloc`)
- Transforming values with `apply`, `map` and `replace`
- Grouping, aggregation and pivot tables (`groupby`, `agg`, `pivot_table`)
- Adding and removing columns

## Run it

The data file is not included. Save it as `csv/telecom_churn.csv`, then run:

```bash
pip install pandas numpy matplotlib seaborn
python topic_1.py
```

The active part needs the columns `churn`, `international plan` and `customer service calls`.

## Tech stack

Python, pandas, NumPy, Matplotlib, Seaborn

## Author

**Malik Mohsin Azhar**, M.Sc. Digital Sciences (Software Architecture), TH Köln

[LinkedIn](https://www.linkedin.com/in/malikmohsinazhar/) · [malikmohsinazhar@gmail.com](mailto:malikmohsinazhar@gmail.com)
