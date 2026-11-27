import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ============================================================
# PAGE CONFIGURATION
# ============================================================

# EXTRA STREAMLIT FUNCTION
# We are using this only to configure the browser page.

st.set_page_config(
    page_title="Student Analytics",
    page_icon="",
    # layout="centered"
    layout="wide"
)


df = pd.read_csv("student_performance.csv")

# Subjects
subjects = [
    "Maths",
    "Python",
    "DBMS"
]

# Display data





# SIDEBAR

st.sidebar.markdown(
    "# 🎓 Student Analytics  " 
)

st.sidebar.caption(
    "Interactive Data Analysis Dashboard"
)

st.sidebar.divider()


# Navigation

st.sidebar.subheader("Navigation")

page = st.sidebar.radio(
    "Select Section",
    [
        "🏠 Dashboard",
        "📋 Dataset",
        "👨‍🎓 Student Analysis",
        "📊 Subject Analysis",
        "📈 Relationships",
        "ℹ️ About"
    ]
)



st.sidebar.divider()


# ============================================================
# DASHBOARD FILTERS
# ============================================================

st.sidebar.subheader("Filters")


department_filter = st.sidebar.selectbox(
    "Select Department",
    ["All"] + list(df["Department"].unique())
)


gender_filter = st.sidebar.selectbox(
    "Select Gender",
    ["All"] + list(df["Gender"].unique())
)


# Apply filters

filtered_df = df.copy()


if department_filter != "All":

    filtered_df = filtered_df[
        filtered_df["Department"] == department_filter # IT 
    ]
   
st.dataframe(filtered_df )


if gender_filter != "All":

    filtered_df = filtered_df[
        filtered_df["Gender"] == gender_filter
    ]


# ============================================================
# PAGE 1 — DASHBOARD
# ============================================================

if page == "🏠 Dashboard":

    st.title("🎓 Student Performance Analytics")

    st.write(
        "Interactive dashboard for analysing "
        "student academic performance."
    )

    st.divider()


    # --------------------------------------------------------
    # METRICS
    # --------------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.metric(
            "Total Students",
            len(filtered_df)
        )


    with col2:

        average_marks = filtered_df["Average_Marks"].mean()

        st.metric(
            "Average Marks",
            round(average_marks, 0)
        )


    with col3:

        average_attendance = filtered_df[
            "Attendance"
        ].mean()

        st.metric(
            "Average Attendance",
            f"{average_attendance:.2f}%"
        )


    with col4:

        average_study = filtered_df[
            "Study_Hours"
        ].mean()

        st.metric(
            "Avg Study Hours",
            f"{average_study:.1f}"
        )


    st.divider()


    # --------------------------------------------------------
    # BAR CHART
    # --------------------------------------------------------

    st.subheader("📊 Average Marks by Subject")


    subject_average = filtered_df[
        subjects
    ].mean()


    chart_df = pd.DataFrame({
        "Subject": subjects,
        "Average Marks": subject_average.values
    })


    st.bar_chart(
        chart_df,
        x="Subject",
        y="Average Marks"
    )


    # --------------------------------------------------------
    # LINE CHART
    # --------------------------------------------------------

    st.subheader("📈 Student Performance")


    line_df = filtered_df[
        ["Student_ID", "Average_Marks"]
    ].set_index("Student_ID")
    st.dataframe(line_df)
  

    st.line_chart(
        line_df
    )


    # --------------------------------------------------------
    # AREA CHART
    # --------------------------------------------------------

    st.subheader("📊 Study Hours Overview")


    study_df = filtered_df[
        ["Student_ID", "Study_Hours"]
    ].set_index("Student_ID")


    st.area_chart(
        study_df
    )


# ============================================================
# PAGE 2 — DATASET
# ============================================================

elif page == "📋 Dataset":

    st.title("📋 Dataset")

    st.write(
        "Explore the complete student dataset."
    )


    st.divider()


    # Dataset metrics

    col1, col2 = st.columns(2)


    with col1:

        st.metric(
            "Rows",
            filtered_df.shape[0]
        )


    with col2:

        st.metric(
            "Columns",
            filtered_df.shape[1]
        )


    st.subheader("Student Data")


    st.dataframe(
        filtered_df,
        use_container_width=True
    )


    # Dataset information

    with st.expander("🔍 Dataset Information"):

        st.write(
            "Columns in the dataset:"
        )

        st.write(
            list(filtered_df.columns)
        )


    with st.expander("📊 Statistical Summary"):

        st.dataframe(
            filtered_df.describe()
        )


# ============================================================
# PAGE 3 — STUDENT ANALYSIS
# ============================================================

elif page == "👨‍🎓 Student Analysis":

    st.title("👨‍🎓 Student Analysis")

    st.write(
        "Analyse the performance of individual students."
    )


    student_name = st.selectbox(
        "Select Student",
        filtered_df["Name"].tolist()
    )


    student = filtered_df[
        filtered_df["Name"] == student_name # aman 
    ].iloc[0]

    st.table(student)
   

    st.divider()


    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            "Average Marks",
            round(student["Average_Marks"], 2)
        )


    with col2:

        st.metric(
            "Attendance",
            f"{student['Attendance']}%"
        )


    with col3:

        st.metric(
            "Study Hours",
            student["Study_Hours"]
        )


    st.divider()


    st.subheader(
        f"📊 {student_name}'s Subject Performance"
    )


    student_marks = pd.DataFrame({

        "Subject": subjects,

        "Marks": [
            student["Maths"],
            student["Python"],
            student["DBMS"]
        ]

    })

    # st.dataframe(student_marks)

    st.bar_chart(
        student_marks,
        x="Subject",
        y="Marks"
    )


    with st.expander("View Student Details"):

        # st.write(
        #     "Student ID:",
        #     student["Student_ID"]
        # )

        # st.write(
        #     "Gender:",
        #     student["Gender"]
        # )

        # st.write(
        #     "Department:",
        #     student["Department"]
        # )
        st.table(student)
           

# ============================================================
# PAGE 4 — SUBJECT ANALYSIS
# ============================================================

elif page == "📊 Subject Analysis":

    st.title("📊 Subject Analysis")

    st.write(
        "Compare student performance across subjects."
    )


    st.divider()


    selected_subjects = st.multiselect(
        "Select Subjects",
        subjects,
        default=subjects
    )


    if selected_subjects:

        subject_data = filtered_df[
            selected_subjects
        ]

        # st.table(subject_data )


        subject_average = subject_data.mean()
        st.table(subject_average)


        chart_df = pd.DataFrame({

            "Subject": subject_average.index,

            "Average Marks":
                subject_average.values

        })


        st.subheader(
            "Average Marks"
        )


        st.bar_chart(
            chart_df,
            x="Subject",
            y="Average Marks"
        )


        st.subheader(
            "Subject Performance Table"
        )


        st.dataframe(
            chart_df,
            use_container_width=True
        )


    else:

        st.warning(
            "Please select at least one subject."
        )


# ============================================================
# PAGE 5 — RELATIONSHIPS
# ============================================================

elif page == "📈 Relationships":

    st.title("📈 Relationships Between Variables")

    st.write(
        "Analyse relationships between study hours, "
        "attendance and marks."
    )


    st.divider()


    # --------------------------------------------------------
    # SCATTER CHART
    # --------------------------------------------------------

    st.subheader(
        "Study Hours vs Average Marks"
    )


    st.scatter_chart(
        filtered_df,
        x="Study_Hours",
        y="Average_Marks"
    )


    st.info(
        "This chart helps us understand whether "
        "study hours are related to student marks."
    )


    st.divider()


    # --------------------------------------------------------
    # SEABORN GRAPH
    # --------------------------------------------------------

    st.subheader(
        "Attendance vs Average Marks"
    )


    fig, ax = plt.subplots()


    sns.scatterplot(
        data=filtered_df,
        x="Attendance",
        y="Average_Marks",
        hue="Gender",
        ax=ax
    )


    ax.set_title(
        "Attendance vs Average Marks"
    )

    ax.set_xlabel(
        "Attendance (%)"
    )

    ax.set_ylabel(
        "Average Marks"
    )


    st.pyplot(fig)


    with st.expander(
        "Why are we using Seaborn here?"
    ):

        st.write(
            "Streamlit's scatter_chart() is useful "
            "for a simple scatter plot. "
            "Here we use Seaborn because it allows "
            "us to add Gender as a visual category."
        )


# ============================================================
# PAGE 6 — ABOUT
# ============================================================

elif page == "ℹ️ About":

    st.title("ℹ️ About This Project")


    st.header(
        "Student Performance Analytics Dashboard"
    )


    st.write(
        "This project demonstrates how Streamlit "
        "can be used to convert Python data-analysis "
        "work into an interactive web application."
    )


    st.divider()


    st.subheader("Technologies Used")


    st.write(
        "Python"
    )

    st.write(
        "Pandas"
    )

    st.write(
        "Matplotlib"
    )

    st.write(
        "Seaborn"
    )

    st.write(
        "Streamlit"
    )


    st.subheader(
        "Streamlit Concepts Used"
    )


    st.write(
        "Input widgets, sidebar, columns, "
        "metrics, dataframe, charts, "
        "containers and expanders."
    )


    st.divider()


    st.caption(
        "Student Analytics Dashboard — "
        "Educational Project"
    )


# ============================================================
# FOOTER
# ============================================================

st.sidebar.divider()

st.sidebar.caption(
    "🎓 Student Analytics Dashboard"
)