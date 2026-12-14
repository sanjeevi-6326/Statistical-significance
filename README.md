# Statistical Significance: t-test and Chi-square

**Dataset:** seaborn `tips` (244 restaurant bills). **Significance level:** 0.05

## Run
    pip install pandas scipy matplotlib
    python analysis.py

## Results
| Question | Test | p-value | Decision |
|---|---|---|---|
| Do smokers and non-smokers differ in average bill? | Welch t-test | 0.2008 | Fail to reject H0 |
| Same question, without assuming normal data | Mann-Whitney U | 0.3413 | Fail to reject H0 |
| Is smoking status associated with gender? | Chi-square | 1.0000 | Fail to reject H0 |

## p-value in plain words
The p-value is the chance of seeing a difference at least this big if there were really no difference.

- **0.2008:** if smoking made no difference to bills, a gap this large would still appear about 20 times in 100. So this is weak evidence.
- **1.0000:** female (37.9%) and male (38.2%) smoker shares are almost identical, so the data shows no sign of association.

"Not significant" does not prove there is no difference. It means this data does not give enough evidence of one.

## Choices
- **Welch t-test:** compares two means and does not assume equal variances.
- **Mann-Whitney U:** bills are right-skewed, so this is a cross-check. It compares ranks, not means.
- **Chi-square:** both variables are categorical and all expected counts are above 5. SciPy applies Yates' correction to 2x2 tables.

## What I would do differently next time
Report effect size and confidence intervals along with the p-value, and check the sample size needed (power) before testing.
