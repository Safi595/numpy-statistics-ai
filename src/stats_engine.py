import numpy as np

def compute_mode(arr: np.ndarray) -> float:
    """Return the most frequent value (smallest one if tied)."""
    values, counts = np.unique(arr, return_counts=True)
    return float(values[np.argmax(counts)])

def analyze_numbers(values: list[float]) -> dict:
    """Calculate core descriptive statistics and IQR outliers using NumPy."""
    arr = np.asarray(values, dtype=float)
    if arr.size == 0:
        raise ValueError("Please provide at least one number.")

    q25, median, q75 = np.percentile(arr, [25, 50, 75])
    iqr = q75 - q25
    lower_bound = q25 - 1.5 * iqr
    upper_bound = q75 + 1.5 * iqr
    outliers = arr[(arr < lower_bound) | (arr > upper_bound)]

    return {
        "count": int(arr.size),
        "mean": float(np.mean(arr)),
        "median": float(median),
        "mode": compute_mode(arr),
        "variance": float(np.var(arr, ddof=1)) if arr.size > 1 else 0.0,
        "std_dev": float(np.std(arr, ddof=1)) if arr.size > 1 else 0.0,
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
        "q25": float(q25),
        "q75": float(q75),
        "outliers": [float(x) for x in outliers],
    }

def compute_correlation(x_values: list[float], y_values: list[float]) -> float:
    """Return Pearson correlation between two equal-length numeric columns."""
    x = np.asarray(x_values, dtype=float)
    y = np.asarray(y_values, dtype=float)
    if x.size != y.size or x.size < 2:
        raise ValueError("Both columns need the same length (at least 2 rows).")
    if np.std(x) == 0 or np.std(y) == 0:
        return 0.0
    return float(np.corrcoef(x, y)[0, 1])

def generate_ai_insights(stats: dict, corr: float | None = None) -> list[str]:
    """Turn statistical numbers into plain-language observations."""
    insights = []

    diff = stats["mean"] - stats["median"]
    threshold = 0.1 * stats["std_dev"] if stats["std_dev"] > 0 else 0.01
    if diff > threshold:
        insights.append("Right-skewed data: a few high values are pulling the mean up.")
    elif diff < -threshold:
        insights.append("Left-skewed data: a few low values are pulling the mean down.")
    else:
        insights.append("Balanced distribution: mean and median are close together.")

    if stats["mean"] != 0:
        cv = abs(stats["std_dev"] / stats["mean"])
        if cv < 0.15:
            insights.append("Low spread: values stay tightly grouped around the average.")
        elif cv < 0.35:
            insights.append("Moderate spread: noticeable variation exists across entries.")
        else:
            insights.append("High spread: values vary widely from the average.")

    if stats["outliers"]:
        insights.append(f"Outliers detected (IQR rule): {stats['outliers']}")
    else:
        insights.append("No extreme outliers detected using the IQR rule.")

    if corr is not None:
        if corr >= 0.7:
            insights.append(f"Strong positive correlation ({corr:.2f}) between the two columns.")
        elif corr <= -0.7:
            insights.append(f"Strong negative correlation ({corr:.2f}) between the two columns.")
        else:
            insights.append(f"Weak to moderate correlation ({corr:.2f}) between the two columns.")

    return insights
