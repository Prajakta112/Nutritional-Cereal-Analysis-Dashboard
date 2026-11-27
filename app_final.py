import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Cereal Nutrition Dashboard",
    page_icon="🥣",
    layout="wide")

# Custom Dashboard Styling


# ================= PREMIUM DARK THEME =================

st.markdown("""
<style>

/* MAIN APPLICATION BACKGROUND */
.stApp {
    background: #111827 !important;
    color: #F9FAFB !important;
}

/* MAIN CONTENT AREA */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

/* MAIN HEADINGS */
h1, h2, h3 {
    color: #34D399 !important;
    font-weight: 700 !important;
}

/* NORMAL TEXT */
p, label {
    color: #D1D5DB;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #142D26 0%,
        #193D32 100%
    ) !important;
}

[data-testid="stSidebar"] * {
    color: #F9FAFB;
}

/* METRIC CARDS */
[data-testid="stMetric"] {
    background: #1F2937 !important;
    border: 1px solid #374151;
    border-left: 4px solid #34D399;
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}

[data-testid="stMetricLabel"] {
    color: #9CA3AF !important;
}

[data-testid="stMetricValue"] {
    color: #34D399 !important;
}

/* DROPDOWNS AND INPUTS */
[data-baseweb="select"] > div {
    background: #1F2937 !important;
    border-color: #374151 !important;
    color: white !important;
}

[data-baseweb="select"] * {
    color: #F9FAFB !important;
}

.stTextInput input {
    background: #1F2937 !important;
    color: white !important;
    border: 1px solid #374151 !important;
}

/* DATA TABLES */
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    background: #1F2937 !important;
    border: 1px solid #374151;
    border-radius: 12px;
}

/* CHART CONTAINERS */
[data-testid="stPlotlyChart"],
[data-testid="stPyplot"],
[data-testid="stVegaLiteChart"] {
    background: #1F2937 !important;
    border: 1px solid #374151;
    border-radius: 12px;
    padding: 10px;
}

/* EXPANDERS */
[data-testid="stExpander"] {
    background: #1F2937 !important;
    border: 1px solid #374151;
    border-radius: 12px;
}

/* BUTTONS */
.stButton > button {
    background: #059669 !important;
    color: white !important;
    border: none;
    border-radius: 9px;
    padding: 8px 18px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #047857 !important;
    border: 1px solid #34D399;
}

/* DIVIDERS */
hr {
    border-color: #374151 !important;
}

/* ALERTS */
[data-testid="stAlert"] {
    background: #1F2937;
    border-radius: 10px;
}

/* HIDE DEFAULT FOOTER */
footer {
    visibility: hidden;
}

/* HEADER */
[data-testid="stHeader"] {
    background: transparent;
}

</style>
""", unsafe_allow_html=True)

# =================================================

df = pd.read_csv(r"C:\Users\Lenovo\Downloads\cleaned_Cereals.xls")

st.title("🥣 Cereal Nutritional Analysis Dashboard")




st.markdown("""
This interactive application explores the nutritional profiles and consumer ratings of popular breakfast cereals. 
Use the sidebar options to filter data and discover trends!""")

st.divider()


st.sidebar.markdown("Cereal Nutrition Analysis")

st.sidebar.caption(
    "Interactive Data Analysis Dashboard")

st.sidebar.divider()

st.sidebar.subheader("Navigation")

page = st.sidebar.radio(
    "Select Section", 
    [ 
        "🏠 Dashboard",
        "📋 Dataset",
        "🥣 Cereal Analysis",
        "📊 Nutrient Analysis",
        "📈 Relationships",
        "ℹ️ About"
    ]
)

st.sidebar.divider()

st.sidebar.info("Explore cereals, compare nutrition,"
                "and discover useful insights.")

st.sidebar.subheader("Filters")


mfr_filter = st.sidebar.selectbox(
    "Select Manufacturer",
    ["All"] + list(df["mfr"].unique())
)


type_filter = st.sidebar.selectbox(
    "Select Type",
    ["All"] + list(df["type"].unique())
)

filtered_df = df.copy()


if mfr_filter != "All":

    filtered_df = filtered_df[
        filtered_df["mfr"] == mfr_filter]

if type_filter != "All":

    filtered_df = filtered_df[
        filtered_df["type"] == type_filter]


# ----------------------------------------------------------------------------------------------
# =================================Page 1 = Dashboard========================================================================================


if page == "🏠 Dashboard":

    st.title("🥣 Cereal Nutrition Dashboard")
    st.write("Welcome to the dashboard. This dashboard explores the nutritinal"
              "profiles and ratings of breakfast cereals.")


    col1, col2, col3, col4 = st.columns(4)

    with col1:
            st.metric(
                "Total Cereals",
                len(filtered_df)
            )

    with col2:
            average_calories = filtered_df["calories"].mean()
            st.metric("Average Calories", round(average_calories, 2)
            )

    with col3:
            average_rating = filtered_df["rating"].mean()
            st.metric("Average Rating", f"{average_rating:.1f}%")

    with col4:
        average_sugar = filtered_df["sugars"].mean()
        st.metric("Average Sugars", f"{average_sugar:.1f}")

        st.divider()


    col1, col2 = st.columns([1, 1], gap="medium")

    with col1:
        st.subheader("⭐ Top Rated Cereals")
        top_cereals = filtered_df.nlargest(10, "rating")
        top_cereals = top_cereals.sort_values("rating", ascending = True)


        chart_df = pd.DataFrame({"Cereal": top_cereals["name"], "Rating": top_cereals["rating"]})

        st.bar_chart(
            chart_df,
            x="Cereal",
            y="Rating",
            horizontal= True,
            color="#5B9A72",
            use_container_width=True)

    with col2:
        st.subheader("🍬 Sugar Content by Cereal")
        sugar_cereals = filtered_df.nlargest(10, "sugars")
        sugar_cereals = sugar_cereals.sort_values("sugars", ascending=True)


        chart_df1 = pd.DataFrame({"Cereal": sugar_cereals["name"], "Sugar (grams)": sugar_cereals["sugars"]})

        st.bar_chart(
            chart_df1,
            x="Cereal",
            y="Sugar (grams)",
            horizontal=True,
            color="#E6A15C",
            use_container_width=True)

    st.subheader("📈 Average Values by Nutrient")
    nutrients = ["calories", "protein", "fat", "sodium", "fiber", "carbo", "sugars", "potass", "vitamins"]
    average_values = filtered_df[nutrients].mean().dropna()
    st.bar_chart(average_values)

    st.subheader("💡 Quick Insights")
    if not filtered_df.empty:
        best = filtered_df.loc[filtered_df["rating"].idxmax()]
        low_sugar = filtered_df.loc[filtered_df["sugars"].idxmin()]
        st.success(f"Highest-rated cereal in the filtered data: {best['name']} (rating: {best['rating']:.2f}).")
        st.info(f"Lowest-sugar cereal in the filtered data: {low_sugar['name']} ({low_sugar['sugars']:.1f} g sugar).")
    else:
        st.warning("No cereals match the selected filters. Please change your filters.")


# ======================-Page 2 = Dataset-==================================================================

elif page == "📋 Dataset":

    st.title("📋 Cereal Dataset")
    st.write("Explore the cereal records and inspect the dataset.")
    st.divider()

    col1, col2, col3 = st.columns(3)
    col1.metric("Rows", filtered_df.shape[0])
    col2.metric("Columns", filtered_df.shape[1])
    col3.metric("Missing Values", int(filtered_df.isnull().sum().sum()))


    search_text = st.text_input("Search for a cereal by name")

    display_df = filtered_df.copy()
    if search_text:
        display_df = display_df[
            display_df["name"].str.contains(search_text, case=False, na=False)
        ]

    st.subheader("Cereal Data")
    st.dataframe(display_df, use_container_width=True)

    with st.expander("🔍 Dataset Information"):
        st.write("Columns:", list(filtered_df.columns))
        st.write("Dataset shape:", filtered_df.shape)

    with st.expander("📊 Statistical Summary"):
        st.dataframe(filtered_df.describe())

    with st.expander("🧹 Missing Values"):
            missing_df = filtered_df.isnull().sum().reset_index()
            missing_df.columns = ["Column", "Missing Values"]
            st.dataframe(missing_df, use_container_width=True)


# ============================================================
# PAGE 3 — CEREAL ANALYSIS
# ============================================================

elif page == "🥣 Cereal Analysis":

    st.title("🥣 Individual Cereal Analysis")
    st.write("Select a cereal to explore its nutrition values and rating.")
    st.divider()

    cereal_names = sorted(filtered_df["name"].dropna().unique().tolist())

    if not cereal_names:
        st.warning("No cereals match the filters. Change the sidebar filters and try again.")
    else:
        selected_cereal = st.selectbox("Select Cereal", cereal_names)
        cereal = filtered_df[filtered_df["name"] == selected_cereal].iloc[0]

    st.subheader(f"Nutrition Profile: {selected_cereal}")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Calories", f"{cereal['calories']:.0f}")
    col2.metric("Protein", f"{cereal['protein']:.1f} g")
    col3.metric("Fiber", f"{cereal['fiber']:.1f} g")
    col4.metric("Rating", f"{cereal['rating']:.1f}")

    chart_fields = ["protein", "fat", "fiber", "sugars"]
    chart_values = cereal[chart_fields]

    st.subheader("📊 Nutrition Values")

    Nutrition_data = pd.DataFrame({"Nutrition": ["Protein", "Fat", "Fiber", "Sugar"], "Value":[
         cereal["protein"],
         cereal["fat"],
         cereal["fiber"],
         cereal["sugars"]
    ]})
    st.bar_chart(Nutrition_data.set_index("Nutrition"))

    st.subheader("📊 Nutrition Values")
    st.divider()


    # ============================================================
# PAGE 4 — NUTRIENT ANALYSIS
# ============================================================

elif page == "📊 Nutrient Analysis":

    st.title("📊 Nutrient Analysis")
    st.write("Compare nutrient averages and see how nutrient values are distributed.")
    st.divider()

    nutrients = ["calories", "protein", "fat", "sodium", "fiber", "carbo", "sugars", "potass", "vitamins"]


    selected_nutrients = st.multiselect(
        "Select Nutrients",
        nutrients,
        default=["calories", "protein", "fiber", "sugars"]
    )
    if selected_nutrients:
        st.subheader("Average Nutrient Values")
        nutrient_average = filtered_df[selected_nutrients].mean()
        st.bar_chart(nutrient_average)

        st.subheader("Nutrient Summary")
        st.dataframe(
            filtered_df[selected_nutrients].describe().transpose(),
            use_container_width=True
        )

        chosen_nutrient = st.selectbox("Explore a nutrient distribution", selected_nutrients)
        fig, ax = plt.subplots(figsize = (5,3))
        sns.histplot(filtered_df[chosen_nutrient].dropna(), bins=10, kde=True, ax=ax)
        ax.set_title(f"Distribution of {chosen_nutrient.title()}")
        ax.set_xlabel(chosen_nutrient.title())
        fig.tight_layout()
        st.pyplot(fig, use_container_width=False)
        plt.close(fig)
    else:
        st.warning("Please select at least one nutrient.")


# ============================================================
# PAGE 5 — RELATIONSHIPS
# ============================================================

elif page == "📈 Relationships":

    st.title("📈 Relationships Between Nutrients")
    st.write("Explore whether nutrition values and ratings are related.")
    st.divider()


    st.divider()
    st.subheader("🔎 Explore Two Variables")

    nutrients = ["calories", "protein", "fat", "sodium", "fiber", "carbo", "sugars", "potass", "vitamins"]

    variable_options = nutrients + ["rating"]
    col1, col2 = st.columns(2)
    x_variable = col1.selectbox("Select X-axis", variable_options, index=0)
    y_variable = col2.selectbox("Select Y-axis", variable_options, index=variable_options.index("rating"))

    fig, ax = plt.subplots()
    sns.scatterplot(data=filtered_df, x=x_variable, y=y_variable, ax=ax)
    ax.set_title(f"{x_variable.title()} vs {y_variable.title()}")
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

    correlation_value = filtered_df[x_variable].corr(filtered_df[y_variable])
    st.metric(
        "Correlation Value",
        f"{correlation_value:.2f}" if pd.notna(correlation_value) else "Not available"
    )
    st.info("Correlation shows how two variables move together. It does not prove that one causes the other.")

# ============================================================
# PAGE 6 — ABOUT
# ============================================================

elif page == "ℹ️ About":

    st.title("ℹ️ About This Project")
    st.header("Cereal Nutritional Analysis Dashboard")

    st.write(
        "This project uses Python and Streamlit to explore the nutrition "
        "values and ratings of breakfast cereals."
    )
    st.divider()

    st.subheader("🎯 Project Objectives")
    st.markdown("""
    - Explore nutritional information for different cereals.
    - Compare calories, protein, fat, fiber, and sugar.
    - Identify cereals with high ratings and lower sugar values.
    - Visualize relationships between nutrients and ratings.
    - Present data through an interactive dashboard.
    """)

    st.subheader("🛠️ Technologies Used")
    st.markdown("""
    - **Python:** Main programming language
    - **Pandas:** Data loading and analysis
    - **Streamlit:** Dashboard and interactive widgets
    - **Matplotlib:** Charts
    - **Seaborn:** Statistical charts and heatmap
    """)

    st.subheader("📁 Dataset Details")
    st.write(f"The dataset contains **{df.shape[0]} cereals** and **{df.shape[1]} columns**.")
    st.write("The columns include cereal name, manufacturer, type, calories, protein, fat, sodium, fiber, carbohydrates, sugars, potassium, vitamins, shelf, weight, cups, and rating.")

    st.subheader("✅ Conclusion")
    st.write(
        "The dashboard makes it easier to explore and compare cereals using "
        "their recorded nutritional values and ratings. Findings describe this "
        "dataset and are not individual dietary or medical advice."
    )

# ============================================================
# FOOTER — SAME SIMPLE STYLE AS THE REFERENCE PROJECT
# ============================================================

st.sidebar.divider()
st.sidebar.caption("🥣 Cereal Nutrition Analytics Dashboard")
st.divider()
st.caption("Cereal Nutrition Analytics | Educational Streamlit Project")