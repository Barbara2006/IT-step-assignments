import pandas as pd
import streamlit as st

st.set_page_config(page_title="სტუდენტების მართვა", layout="wide")

CITIES = ["თბილისი", "ბათუმი", "ქუთაისი", "რუსთავი", "გორი", "ზუგდიდი", "თელავი"]
LANGUAGES = ["Python", "JavaScript", "Java", "C++", "C#"]
PAGE_HOME = "🏠 მთავარი"
PAGE_ADD = "➕ სტუდენტის დამატება"
PAGE_LIST = "📋 სტუდენტების სია"
PAGE_STATS = "📊 სტატისტიკა"
ALL_CITIES = "ყველა ქალაქი"

if "students" not in st.session_state:
    st.session_state.students = []


def validate(name, age, score):
    errors = []
    if not name.strip():
        errors.append("სახელი და გვარი არ უნდა იყოს ცარიელი.")
    if not 10 <= age <= 100:
        errors.append("ასაკი უნდა იყოს 10-დან 100-მდე.")
    if not 0 <= score <= 100:
        errors.append("შეფასება უნდა იყოს 0-დან 100-მდე.")
    return errors


def students_table(students):
    df = pd.DataFrame(students)
    df.index = range(1, len(df) + 1)
    return df.rename(columns={
        "name": "სახელი და გვარი",
        "age": "ასაკი",
        "city": "ქალაქი",
        "language": "პროგრამირების ენა",
        "score": "შეფასება",
        "comment": "კომენტარი",
    })


page = st.sidebar.radio("გვერდები", [PAGE_HOME, PAGE_ADD, PAGE_LIST, PAGE_STATS])
students = st.session_state.students
scores = [s["score"] for s in students]

if page == PAGE_HOME:
    st.title("სტუდენტების მართვის სისტემა")
    st.markdown("აპლიკაციაში შეგიძლიათ დაამატოთ სტუდენტები, ნახოთ მათი სია და შეფასებების სტატისტიკა.")
    col1, col2, col3 = st.columns(3)
    col1.metric("სტუდენტების რაოდენობა", len(students))
    col2.metric("საშუალო ქულა", round(sum(scores) / len(scores), 1) if scores else 0)
    col3.metric("საუკეთესო ქულა", max(scores) if scores else 0)

elif page == PAGE_ADD:
    st.title("სტუდენტის დამატება")
    with st.form("add_student", clear_on_submit=True):
        name = st.text_input("სახელი და გვარი")
        age = st.number_input("ასაკი", min_value=0, max_value=150, value=18, step=1)
        city = st.selectbox("ქალაქი", CITIES)
        language = st.radio("პროგრამირების ენა", LANGUAGES, horizontal=True)
        score = st.slider("შეფასება (0–100)", 0, 100, 50)
        comment = st.text_area("დამატებითი კომენტარი")
        submitted = st.form_submit_button("სტუდენტის დამატება")
    if submitted:
        errors = validate(name, int(age), int(score))
        for message in errors:
            st.error(message)
        if not errors:
            students.append({
                "name": name.strip(),
                "age": int(age),
                "city": city,
                "language": language,
                "score": int(score),
                "comment": comment.strip(),
            })
            st.success(f"სტუდენტი {name.strip()} დაემატა.")

elif page == PAGE_LIST:
    st.title("სტუდენტების სია")
    if not students:
        st.info("სტუდენტები ჯერ არ არის დამატებული.")
    else:
        cities = sorted({s["city"] for s in students})
        chosen = st.selectbox("ქალაქი", [ALL_CITIES] + cities)
        shown = students if chosen == ALL_CITIES else [s for s in students if s["city"] == chosen]
        st.write(f"სტუდენტები: {len(shown)}")
        st.dataframe(students_table(shown))
        for s in shown:
            with st.expander(f"{s['name']} - {s['score']} ქულა"):
                st.write(f"ასაკი: {s['age']}")
                st.write(f"ქალაქი: {s['city']}")
                st.write(f"პროგრამირების ენა: {s['language']}")
                st.write(f"შეფასება: {s['score']}")
                if s["comment"]:
                    st.write(f"კომენტარი: {s['comment']}")

elif page == PAGE_STATS:
    st.title("სტატისტიკა")
    if not students:
        st.info("სტუდენტები ჯერ არ არის დამატებული.")
    else:
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("საშუალო შეფასება", round(sum(scores) / len(scores), 1))
        col2.metric("ყველაზე მაღალი შეფასება", max(scores))
        col3.metric("ყველაზე დაბალი შეფასება", min(scores))
        col4.metric("90 ან მეტი ქულა", sum(1 for x in scores if x >= 90))
        chart = pd.DataFrame({"შეფასება": scores}, index=[s["name"] for s in students])
        st.line_chart(chart)
        st.bar_chart(chart)
