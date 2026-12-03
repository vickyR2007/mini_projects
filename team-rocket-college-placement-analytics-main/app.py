
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from modules.data_manager import (
    load_students,
    save_students,
    add_student,
    validate_students
)

from modules.analytics import (
    calculate_average_cgpa,
    placement_percentage,
    department_statistics,
    company_statistics
)

from modules.data_structures import LinkedList, InterviewQueue

from modules.algorithms import (
    binary_search_student,
    selection_sort_by_cgpa
)

from modules.charts import (
    show_department_chart,
    show_company_chart,
    show_placement_status_chart
)


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="DBIT Placement Analytics",
    page_icon="🎓",
    layout="wide"
)


# --------------------------------------------------
# 2. ORIGINAL DASHBOARD STYLING
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

:root {
    --bg:#08090c;
    --panel:#121318;
    --panel2:#18191f;
    --ink:#f5f5f7;
    --muted:#a0a1aa;
    --line:#292a31;
    --red:#f04452;
    --red2:#b8162a;
}

.stApp {
    background:
    radial-gradient(ellipse at 12% 5%,rgba(189,20,43,.24),transparent 32%),
    radial-gradient(ellipse at 88% 28%,rgba(125,12,31,.20),transparent 34%),
    linear-gradient(135deg,#08090c 0%,#101014 48%,#09090b 100%);
    background-size:140% 140%;
    animation:ambientShift 18s ease-in-out infinite alternate;
    color:var(--ink);
    font-family:'DM Sans',sans-serif;
}

@keyframes ambientShift {
    0% {background-position:0% 0%}
    100% {background-position:100% 75%}
}

@keyframes riseIn {
    from {opacity:0;transform:translateY(14px)}
    to {opacity:1;transform:translateY(0)}
}

@keyframes softPulse {
    0%,100% {
        box-shadow:0 8px 28px rgba(0,0,0,.22),
        inset 0 1px rgba(255,255,255,.025)
    }
    50% {
        box-shadow:0 10px 32px rgba(240,68,82,.10),
        inset 0 1px rgba(255,255,255,.04)
    }
}

[data-testid="stHeader"] {
    background:rgba(8,9,12,.45);
}

[data-testid="stSidebar"] {
    background:linear-gradient(180deg,#111114 0%,#09090b 100%);
    border-right:1px solid #28282e;
}

[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    padding-top:1rem;
}

.top-brand {
    display:flex;
    align-items:center;
    gap:12px;
    flex-wrap:wrap;
    padding:13px 18px;
    min-height:66px;
    border:1px solid #323239;
    border-left:3px solid #e33443;
    border-radius:14px;
    background:linear-gradient(110deg,rgba(32,20,23,.96),rgba(17,17,21,.96));
    box-shadow:0 8px 28px rgba(0,0,0,.25);
}

.brand-cap {
    font-size:1.8rem;
    filter:drop-shadow(0 0 9px rgba(240,68,82,.35));
}

.brand-name {
    color:#fff;
    font-family:'Manrope',sans-serif;
    font-size:1.22rem;
    font-weight:800;
    letter-spacing:.01em;
}

.brand-name b {
    color:#ff5966;
}

.top-brand small {
    color:#aaaab3;
    flex-basis:100%;
    margin-left:49px;
    margin-top:-10px;
    font-size:.78rem;
}

[data-testid="stRadio"] > div {
    gap:8px;
    justify-content:flex-end;
    flex-wrap:wrap;
}

[data-testid="stRadio"] label {
    border:1px solid #34343b;
    border-radius:10px;
    background:#151519;
    padding:9px 14px!important;
    transition:all .2s ease;
}

[data-testid="stRadio"] label:hover {
    border-color:#a93340;
    background:#211417;
}

[data-testid="stRadio"] label:has(input:checked) {
    border-color:#e33443;
    background:linear-gradient(135deg,#e33443,#8e1021);
    box-shadow:0 5px 18px rgba(219,37,57,.2);
}

@media(max-width:900px) {
    .top-brand {margin-bottom:10px;}
    [data-testid="stRadio"] > div {justify-content:flex-start;}
}

.block-container {
    padding-top:2.2rem;
    padding-bottom:3rem;
    max-width:1450px;
    animation:riseIn .7s ease-out both;
}

[data-testid="stSidebar"] * {
    color:#e9e9ed;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding:7px 9px;
    border-radius:9px;
    transition:background .2s ease,color .2s ease;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background:rgba(240,68,82,.12);
    color:#ff737e;
}

h1,h2,h3,h4 {
    color:var(--ink)!important;
    font-family:'Manrope',sans-serif!important;
    letter-spacing:-.03em;
}

h1 {
    font-size:2.4rem!important;
    font-weight:800!important;
}

h2 {
    font-size:1.2rem!important;
    font-weight:700!important;
}

h3,h4 {
    font-weight:700!important;
}

p,label,[data-testid="stCaptionContainer"] {
    color:#aaaab3;
}

[data-testid="stMetric"] {
    background:linear-gradient(145deg,rgba(27,27,33,.97),rgba(17,17,21,.97));
    border:1px solid #303037;
    border-top:2px solid #8e1e2b;
    border-radius:16px;
    padding:18px 20px;
    box-shadow:0 8px 28px rgba(0,0,0,.22),inset 0 1px rgba(255,255,255,.025);
    animation:softPulse 7s ease-in-out infinite;
    transition:transform .25s ease,border-color .25s ease;
}

[data-testid="stMetric"]:hover {
    transform:translateY(-4px);
    border-color:#a93340;
}

[data-testid="stMetricLabel"] {
    color:#aaaab3!important;
    font-size:.86rem!important;
}

[data-testid="stMetricValue"] {
    color:#fff!important;
    font-family:'Manrope',sans-serif;
    font-size:1.8rem!important;
    font-weight:800!important;
}

[data-testid="stMetricDelta"] {
    color:#ff737e!important;
    font-size:.78rem;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius:18px;
}

.stButton>button,.stDownloadButton>button {
    border-radius:10px;
    border:1px solid #fa5965;
    background:linear-gradient(135deg,#e33443,#a90e23);
    color:white;
    font-weight:700;
    padding:.55rem 1rem;
    transition:transform .2s ease,box-shadow .2s ease;
}

.stButton>button:hover,.stDownloadButton>button:hover {
    background:linear-gradient(135deg,#f24b58,#bd172e);
    color:white;
    transform:translateY(-2px);
    box-shadow:0 7px 20px rgba(219,37,57,.25);
}

[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stSelectbox"]>div,
[data-testid="stMultiSelect"]>div {
    background:#17171c!important;
    color:#f5f5f7!important;
    border-color:#35353d!important;
}

[data-baseweb="select"]>div {
    background:#17171c;
    border-color:#35353d;
}

hr {
    border-color:#292a31;
}

@media (prefers-reduced-motion: reduce) {
    *,*::before,*::after {
        animation-duration:.01ms!important;
        animation-iteration-count:1!important;
        scroll-behavior:auto!important;
        transition-duration:.01ms!important;
    }
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 3. LOAD STUDENT DATA
# --------------------------------------------------

def load_data():
    return load_students()


df = load_data()


# --------------------------------------------------
# 4. BRAND AND NAVIGATION
# --------------------------------------------------

brand_col, nav_col = st.columns(
    [1.1, 2.2],
    vertical_alignment="center"
)

with brand_col:
    st.markdown(
        "<div class='top-brand'>"
        "<span class='brand-cap'>🎓</span>"
        "<span class='brand-name'>DBIT <b>PLACEMENT</b></span>"
        "<small>Smart College Placement System</small>"
        "</div>",
        unsafe_allow_html=True
    )

with nav_col:
    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Registration",
            "Student Records"
        ],
        horizontal=True,
        label_visibility="collapsed",
        key="top_navigation"
    )


# --------------------------------------------------
# 5. DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.markdown(
        "<div style='color:#ff5966;font-weight:700;"
        "letter-spacing:.1em;font-size:.76rem'>"
        "CAREER OUTCOMES · DBIT</div>",
        unsafe_allow_html=True
    )

    st.title("Placement overview")

    st.caption(
        "Don Bosco Institute of Technology, Bengaluru "
        " · Student placement snapshot"
    )

    if df.empty:
        st.warning(
            "No student records available. Register students first."
        )

    else:

        view = df.copy()

        departments = sorted(
            view["department"].dropna().unique().tolist()
        )

        selected_departments = st.multiselect(
            "Departments",
            departments,
            default=departments,
            placeholder="All departments"
        )

        view = view[
            view["department"].isin(selected_departments)
        ]

        total = len(view)

        placed = int(
            (view["placement_status"] == "Placed").sum()
        )

        not_placed = int(
            (view["placement_status"] == "Not Placed").sum()
        )

        in_process = int(
            (view["placement_status"] == "Waiting").sum()
        )

        percentage = placement_percentage(view)

        avg_cgpa = calculate_average_cgpa(view)

        department_count = view["department"].nunique()

        # METRICS

        st.markdown("#### At a glance")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total students", f"{total:,}")

        c2.metric(
            "Placed",
            f"{placed:,}",
            f"{percentage:.1f}% of students"
        )

        c3.metric(
            "Awaiting placement",
            f"{not_placed + in_process:,}"
        )

        c4.metric(
            "Average CGPA",
            f"{avg_cgpa:.2f}"
        )

        st.markdown(
            "<div style='height:12px'></div>",
            unsafe_allow_html=True
        )

        # ORIGINAL PLACEMENT CHARTS

        left, right = st.columns(
            [1, 1.35],
            gap="large"
        )

        with left:

            st.markdown("#### Placement outcomes")

            st.caption("Share of students placed so far")

            status = (
                view["placement_status"]
                .value_counts()
            )

            if status.empty:

                st.info("No placement data available.")

            else:

                fig, ax = plt.subplots(
                    figsize=(5.2, 3.5),
                    facecolor="#121318"
                )

                colors = [
                    "#f04452" if label == "Placed"
                    else "#45454d"
                    for label in status.index
                ]

                wedges, _ = ax.pie(
                    status.values,
                    colors=colors,
                    startangle=90,
                    counterclock=False,
                    wedgeprops={
                        "width": .30,
                        "edgecolor": "#121318",
                        "linewidth": 3
                    }
                )

                ax.text(
                    0, .08,
                    f"{percentage:.0f}%",
                    ha="center",
                    va="center",
                    fontsize=25,
                    weight="bold",
                    color="#f5f5f7"
                )

                ax.text(
                    0, -.19,
                    "PLACED",
                    ha="center",
                    va="center",
                    fontsize=9,
                    weight="bold",
                    color="#aaaab3"
                )

                ax.legend(
                    wedges,
                    [
                        f"{k} · {v}"
                        for k, v in status.items()
                    ],
                    loc="lower center",
                    bbox_to_anchor=(.5, -.08),
                    ncol=2,
                    frameon=False,
                    fontsize=9
                )

                ax.set(aspect="equal")

                fig.tight_layout()

                st.pyplot(
                    fig,
                    use_container_width=True
                )

                plt.close(fig)

        with right:

            st.markdown("#### Students by department")

            st.caption(
                f"{department_count} departments in the current view"
            )

            dept = (
                view["department"]
                .value_counts()
                .sort_values()
            )

            if dept.empty:

                st.info("No department data available.")

            else:

                fig, ax = plt.subplots(
                    figsize=(7, 3.5),
                    facecolor="#121318"
                )

                bars = ax.barh(
                    dept.index.astype(str),
                    dept.values,
                    color="#e33443",
                    height=.58
                )

                ax.bar_label(
                    bars,
                    padding=7,
                    color="#d0d0d5",
                    fontsize=9
                )

                ax.set_xlabel(
                    "Number of students",
                    color="#aaaab3",
                    fontsize=9
                )

                ax.spines[["top", "right", "left"]].set_visible(False)

                ax.spines["bottom"].set_color("#e5eaf2")

                ax.tick_params(
                    axis="y",
                    length=0,
                    colors="#aaaab3"
                )

                ax.tick_params(
                    axis="x",
                    length=0,
                    colors="#aaaab3"
                )

                ax.grid(
                    axis="x",
                    color="#292a31",
                    linewidth=.8
                )

                ax.set_axisbelow(True)

                ax.set_xlim(
                    0,
                    max(dept.values) * 1.18
                )

                fig.tight_layout()

                st.pyplot(
                    fig,
                    use_container_width=True
                )

                plt.close(fig)

        # ACADEMIC PROFILE

        st.markdown("#### Academic profile")

        cgpa_values = view["cgpa"].dropna()

        if cgpa_values.empty:

            st.info("No valid CGPA values available.")

        else:

            fig, ax = plt.subplots(
                figsize=(10, 2.5),
                facecolor="#121318"
            )

            ax.hist(
                cgpa_values,
                bins=np.arange(0, 11, 1),
                color="#d72b3d",
                edgecolor="#292a31",
                linewidth=2
            )

            ax.set_xlim(0, 10)

            ax.set_xticks(range(0, 11))

            ax.set_xlabel("CGPA", color="#aaaab3", fontsize=9)

            ax.set_ylabel("Students", color="#aaaab3", fontsize=9)

            ax.spines[["top", "right", "left"]].set_visible(False)

            ax.spines["bottom"].set_color("#e5eaf2")

            ax.tick_params(colors="#aaaab3", length=0)

            ax.grid(
                axis="y",
                color="#292a31",
                linewidth=.8
            )

            ax.set_axisbelow(True)

            fig.tight_layout()

            st.pyplot(
                fig,
                use_container_width=True
            )

            plt.close(fig)

        # --------------------------------------------------
        # 6. ELIGIBILITY SHORTLIST
        # --------------------------------------------------

        st.divider()

        st.markdown("#### Placement eligibility")

        threshold = st.slider(
            "Minimum CGPA threshold",
            min_value=0.0,
            max_value=10.0,
            value=7.0,
            step=0.1
        )

        eligible = view[
            view["cgpa"] > threshold
        ].sort_values(
            by="cgpa",
            ascending=False
        )

        non_eligible = view[
            view["cgpa"] <= threshold
        ].sort_values(
            by="cgpa",
            ascending=False
        )

        e1, e2 = st.columns(2)

        e1.metric(
            "Eligible students",
            len(eligible)
        )

        e2.metric(
            "Below or equal to threshold",
            len(non_eligible)
        )

        st.markdown("**Eligible student list**")

        st.dataframe(
            eligible,
            use_container_width=True,
            hide_index=True
        )

        # --------------------------------------------------
        # 7. TOP 10 STUDENTS USING SELECTION SORT
        # --------------------------------------------------

        st.divider()

        st.markdown("#### Top 10 students by CGPA")

        ranked_students = selection_sort_by_cgpa(view)

        top_10 = ranked_students.head(10)

        st.dataframe(
            top_10,
            use_container_width=True,
            hide_index=True
        )

        # --------------------------------------------------
        # 8. DEPARTMENT AND COMPANY STATISTICS
        # --------------------------------------------------

        st.divider()

        st.markdown("#### Placement statistics")

        dept_stats = department_statistics(view)

        company_stats = company_statistics(view)

        tab1, tab2 = st.tabs(
            [
                "Department statistics",
                "Company recruitment"
            ]
        )

        with tab1:

            st.dataframe(
                dept_stats,
                use_container_width=True,
                hide_index=True
            )

            show_department_chart(view)

        with tab2:

            st.dataframe(
                company_stats,
                use_container_width=True,
                hide_index=True
            )

            show_company_chart(view)

        # --------------------------------------------------
        # 9. DATA STRUCTURES INTEGRATION
        # --------------------------------------------------

        st.divider()

        st.markdown("#### Student data structures")

        students = view.to_dict("records")

        linked_list = LinkedList()

        interview_queue = InterviewQueue()

        for student in students:

            linked_list.insert(student)

            if student["placement_status"] == "Waiting":

                interview_queue.enqueue(student)

        ds1, ds2 = st.columns(2)

        ds1.metric(
            "Linked List records",
            linked_list.count()
        )

        ds2.metric(
            "Students in interview queue",
            interview_queue.size()
        )

        with st.expander("View interview queue"):

            if interview_queue.is_empty():

                st.info("No students waiting for interviews.")

            else:

                queue_students = interview_queue.display()

                st.write(
                    interview_queue.students
                )


# --------------------------------------------------
# 10. STUDENT REGISTRATION
# --------------------------------------------------

elif page == "Registration":

    st.title("📝 Student Registration")

    st.subheader("Enter Student Details")

    with st.form("student_registration"):

        name = st.text_input("Student Name")

        usn = st.text_input("USN")

        department = st.selectbox(
            "Department",
            ["CSE", "ISE", "ECE", "AIML", "ME", "CIVIL"]
        )

        cgpa = st.number_input(
            "CGPA",
            min_value=0.0,
            max_value=10.0,
            value=0.0,
            step=0.1
        )

        skills = st.text_input(
            "Skills",
            placeholder="Python, Java, SQL"
        )

        status = st.selectbox(
            "Placement Status",
            ["Not Placed", "Placed", "Waiting"]
        )

        company = st.text_input(
            "Company Name",
            placeholder="Enter company name if placed"
        )

        submitted = st.form_submit_button(
            "➕ Register Student"
        )

    if submitted:

        if not name.strip() or not usn.strip():

            st.error("Please enter Student Name and USN.")

        elif status == "Placed" and not company.strip():

            st.error("Please enter the company name for placed students.")

        else:

            current_df = load_data()

            if usn.strip().upper() in current_df["usn"].values:

                st.error("USN already exists!")

            else:

                new_df = add_student(
                    current_df,
                    name.strip(),
                    usn.strip().upper(),
                    department,
                    cgpa,
                    skills.strip(),
                    status,
                    company.strip() if status == "Placed" else ""
                )

                errors = validate_students(new_df)

                if errors:

                    for error in errors:
                        st.error(error)

                else:

                    save_students(new_df)

                    st.success(
                        "Student Registered Successfully!"
                    )

                    st.rerun()


# --------------------------------------------------
# 11. STUDENT RECORDS
# --------------------------------------------------

elif page == "Student Records":

    st.title("📋 Student Records")

    df = load_data()

    if df.empty:

        st.warning("No student records found.")

    else:

        st.markdown("#### Search student")

        search_method = st.radio(
            "Search method",
            ["Binary search by USN", "Filter by name"],
            horizontal=True
        )

        if search_method == "Binary search by USN":

            search_usn = st.text_input(
                "Enter student USN",
                placeholder="Example: 1DB25CS001"
            )

            if search_usn.strip():

                result = binary_search_student(
                    df,
                    search_usn
                )

                if result is None:

                    st.error("Student not found.")

                else:

                    st.success("Student found!")

                    st.dataframe(
                        pd.DataFrame([result]),
                        use_container_width=True,
                        hide_index=True
                    )

        else:

            search_name = st.text_input(
                "Search by student name"
            )

            if search_name.strip():

                df = df[
                    df["name"].str.contains(
                        search_name,
                        case=False,
                        na=False
                    )
                ]

        # FILTERS

        st.divider()

        st.markdown("#### Filter records")

        col1, col2 = st.columns(2)

        with col1:

            departments = sorted(
                df["department"].dropna().unique().tolist()
            )

            selected_dept = st.multiselect(
                "Department",
                departments,
                default=departments
            )

        with col2:

            statuses = sorted(
                df["placement_status"].dropna().unique().tolist()
            )

            selected_status = st.multiselect(
                "Placement status",
                statuses,
                default=statuses
            )

        filtered_df = df[
            df["department"].isin(selected_dept)
            &
            df["placement_status"].isin(selected_status)
        ]

        # RECORD DISPLAY

        st.markdown("#### All student records")

        st.write(
            "Total Records:",
            len(filtered_df)
        )

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        # DOWNLOAD

        csv = filtered_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇️ Download Student Records",
            data=csv,
            file_name="DBIT_Student_Records.csv",
            mime="text/csv"
        )
        
#completed
