import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# STEP 1: Create student dataset

data = {
    "Student": [
        "Aarav", "Priya", "Rahul", "Sneha", "Rohan",
        "Ananya", "Karan", "Meera", "Ishita", "Arjun",
        "Neha", "Vikram", "Pooja", "Aditya", "Riya",
        "Kabir", "Diya", "Manav", "Simran", "Dev",
        "Tanya", "Yash", "Nisha", "Varun", "Aditi"
    ],

    "Python": [
        95, 88, 65, 92, 78, 96, 55, 84, 90, 89,
        72, 81, 94, 67, 86, 91, 77, 83, 69, 98,
        85, 73, 88, 79, 93
    ],

    "Java": [
        90, 85, 60, 89, 75, 94, 58, 80, 92, 86,
        70, 84, 96, 65, 82, 93, 79, 85, 68, 97,
        88, 74, 87, 76, 91
    ],

    "Mathematics": [
        88, 90, 62, 95, 80, 92, 50, 86, 89, 91,
        75, 83, 97, 64, 85, 94, 78, 88, 66, 96,
        87, 71, 90, 77, 92
    ],

    "DBMS": [
        92, 87, 68, 90, 82, 95, 57, 85, 91, 88,
        73, 86, 93, 69, 84, 96, 80, 89, 65, 99,
        86, 76, 91, 81, 94
    ],

    "Computer_Networks": [
        85, 89, 63, 94, 76, 90, 52, 82, 88, 93,
        71, 80, 95, 66, 87, 92, 75, 86, 67, 98,
        84, 72, 89, 78, 91
    ]
}

df = pd.DataFrame(data)

subjects = [
    "Python",
    "Java",
    "Mathematics",
    "DBMS",
    "Computer_Networks"
]

print("STUDENT DATAFRAME")
print(df)


# STEP 2: Calculate subject-wise averages

subject_averages = df[subjects].mean()

print("\nAVERAGE MARKS PER SUBJECT")
print(subject_averages)


# STEP 3: Calculate total marks and percentage

df["Total_Marks"] = df[subjects].sum(axis=1)

df["Percentage"] = (
    df["Total_Marks"] / (len(subjects) * 100)
) * 100

print("\nSTUDENT TOTALS AND PERCENTAGES")
print(df[["Student", "Total_Marks", "Percentage"]])


# STEP 4: Assign grades

grade_conditions = [
    df["Percentage"] >= 90,
    df["Percentage"] >= 80,
    df["Percentage"] >= 70,
    df["Percentage"] >= 60
]

grade_values = ["A", "B", "C", "D"]

df["Grade"] = np.select(
    grade_conditions,
    grade_values,
    default="F"
)

print("\nFINAL STUDENT PERFORMANCE REPORT")
print(
    df[[
        "Student",
        "Total_Marks",
        "Percentage",
        "Grade"
    ]]
)


# STEP 5: Calculate grade distribution

grade_distribution = (
    df["Grade"].value_counts().reindex(
        ["A", "B", "C", "D", "F"],
        fill_value=0
    )
)

print("\nGRADE DISTRIBUTION")
print(grade_distribution)


# STEP 6: BAR CHART - Average marks per subject

plt.figure(figsize=(11, 6))

colors = [
    "royalblue",
    "orange",
    "seagreen",
    "tomato",
    "mediumpurple"
]

bars = plt.bar(
    subject_averages.index,
    subject_averages.values,
    color=colors,
    edgecolor="black",
    label="Average Marks"
)

# Add value labels above bars
for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 0.5,
        f"{height:.2f}",
        ha="center",
        fontsize=10
    )

plt.title(
    "Average Marks Comparison by Subject",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)

plt.xticks(rotation=15)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()

plt.savefig(
    "subject_average_bar.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# STEP 7: PIE CHART - Grade distribution

plt.figure(figsize=(8, 7))

# Convert counts into percentages
grade_percentages = (
    grade_distribution / len(df)
) * 100

# Explode the largest grade category
explode = [0] * len(grade_distribution)

largest_index = np.argmax(grade_distribution.values)
explode[largest_index] = 0.12

plt.pie(
    grade_distribution.values,
    labels=grade_distribution.index,
    autopct="%1.1f%%",
    startangle=90,
    explode=explode,
    shadow=True,
    pctdistance=0.75
)

plt.title(
    "Percentage Distribution of Student Grades",
    fontsize=15,
    fontweight="bold"
)

plt.legend(
    labels=[
        f"{grade}: {count} students"
        for grade, count in grade_distribution.items()
    ],
    title="Grade Categories",
    loc="best"
)

plt.tight_layout()

plt.savefig(
    "grade_distribution_pie.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# STEP 8: HISTOGRAM - Overall percentage distribution

plt.figure(figsize=(10, 6))

plt.hist(
    df["Percentage"],
    bins=8,
    color="skyblue",
    edgecolor="black",
    alpha=0.85,
    label="Student Percentages"
)

plt.title(
    "Distribution of Overall Student Percentages",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")

plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.5
)

plt.legend()
plt.tight_layout()

plt.savefig(
    "overall_percentage_histogram.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# STEP 9: Save final student report

df.to_csv(
    "student_performance_report.csv",
    index=False
)

print("\nALL CHARTS AND REPORT SAVED SUCCESSFULLY!")

print("1. subject_average_bar.png")
print("2. grade_distribution_pie.png")
print("3. overall_percentage_histogram.png")
print("4. student_performance_report.csv")