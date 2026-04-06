-- Project Overview
This project explores the relationships between various factors in the movie industry, such as Budget, Gross Revenue, and User Ratings. The goal is to determine which variables are the strongest predictors of a movie's financial success.

-- Data Cleaning Process
To ensure high data integrity, the following steps were taken:

        Handling Missing Values: Instead of using a global average, I used a Grouped Median Imputation. Missing values for budget, gross, and rating were filled based on the median of their respective Genre.

        Handling Residual Nulls: Any categories that were entirely empty were back-filled with the global median to ensure a complete dataset for mathematical analysis.

        Data Types: Converted financial columns to proper numeric formats while handling NaN constraints.

--Statisitcal Analysis

Correlation Methods
I analyzed the data using multiple correlation coefficients to account for different data distributions:Pearson:
     To check for linear relationships.Spearman: Used as the primary metric to account for outliers (blockbusters) by focusing on the rank of the data rather than raw values.

Visualization
Correlation Heatmaps: Used Seaborn to visualize the "hot spots" of data relationships.Filtered Matrix:    
    Extracted "High Correlation" pairs where the coefficient ($r$) was between 0.5 and 1.0 to isolate the most significant drivers of revenue.

Key Findings
Strongest Correlation: Found between Budget and Gross Revenue, confirming that higher investment typically leads to higher returns.

Rating Impact: Observed the relationship between audience sentiment and long-term financial performance.


--Tools Used

Python 3.14

Pandas: Data manipulation and grouped transformations.

Seaborn & Matplotlib: Heatmaps and data visualization.

Kagglehub: Data acquisition.