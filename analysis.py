"""Statistical significance: Welch t-test, Mann-Whitney U and chi-square on the tips dataset."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

ALPHA = 0.05
df = pd.read_csv("tips.csv")


def verdict(p):
    if p < ALPHA:
        return "Significant: reject H0"
    return "Not significant: fail to reject H0"


# 1. Do smokers and non-smokers have different average bills?
smoker = df.loc[df.smoker == "Yes", "total_bill"]
non_smoker = df.loc[df.smoker == "No", "total_bill"]
t, p_t = stats.ttest_ind(smoker, non_smoker, equal_var=False)
print("Welch t-test (total_bill: smoker vs non-smoker)")
print(f"  n = {len(smoker)} vs {len(non_smoker)}, mean = {smoker.mean():.2f} vs {non_smoker.mean():.2f}")
print(f"  t = {t:.3f}, p = {p_t:.4f} -> {verdict(p_t)}")

# 2. Bills are skewed, so cross-check with a non-parametric test
u, p_u = stats.mannwhitneyu(smoker, non_smoker)
print("Mann-Whitney U")
print(f"  skew = {df.total_bill.skew():.2f}, U = {u:.0f}, p = {p_u:.4f} -> {verdict(p_u)}")

# 3. Is smoking status associated with gender?
table = pd.crosstab(df.sex, df.smoker)
chi2, p_c, dof, expected = stats.chi2_contingency(table)
print("Chi-square test (sex vs smoker)")
print(table.to_string())
print(f"  smallest expected count = {expected.min():.1f}")
print(f"  chi2 = {chi2:.4f}, dof = {dof}, p = {p_c:.4f} -> {verdict(p_c)}")

fig, ax = plt.subplots(1, 2, figsize=(10, 4.5))
ax[0].boxplot([smoker, non_smoker])
ax[0].set_xticklabels(["Smoker", "Non-smoker"])
ax[0].set_title(f"Total bill (Welch t-test p = {p_t:.3f})")
pct = pd.crosstab(df.sex, df.smoker, normalize="index") * 100
pct.plot(kind="bar", ax=ax[1], rot=0)
ax[1].set_title(f"Smoker % by gender (chi-square p = {p_c:.3f})")
ax[1].set_ylabel("%")
plt.tight_layout()
plt.savefig("results.png", dpi=150)
