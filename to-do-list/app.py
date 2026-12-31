import sqlite3
from contextlib import closing
from datetime import date

import pandas as pd
import plotly.express as px
import streamlit as st

DB = "todo.db"
CATEGORIES = ["Work", "Personal", "Other"]


def run(sql, values=()):
    """Runs one SQL command and returns its rows."""
    with closing(sqlite3.connect(DB)) as conn, conn:
        return conn.execute(sql, values).fetchall()


run("""CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT NOT NULL,
    due_date DATE,
    category TEXT,
    completed BOOLEAN DEFAULT 0
)""")

st.set_page_config(page_title="To-Do List", page_icon="📝")
st.title("To-Do List")

with st.sidebar.form("new", clear_on_submit=True):
    st.subheader("New task")
    task = st.text_input("What do you have to do?")
    due = st.date_input("Until when?", value=date.today())
    category = st.selectbox("Category", CATEGORIES)
    if st.form_submit_button("Add") and task.strip():
        run("INSERT INTO tasks (task, due_date, category, completed) VALUES (?, ?, ?, 0)", (task.strip(), due.isoformat(), category))


def set_done(task_id):
    run("UPDATE tasks SET completed = ? WHERE id = ?", (int(st.session_state[f"done{task_id}"]), task_id))


def delete(task_id):
    run("DELETE FROM tasks WHERE id = ?", (task_id,))


tasks = run("SELECT id, task, due_date, category, completed FROM tasks ORDER BY completed, due_date, id")
if not tasks:
    st.info("Nothing to do. Add your first task on the left.")
for task_id, text, due_date, category, completed in tasks:
    name, info, button = st.columns([5, 3, 1], vertical_alignment="center")
    name.checkbox(text, value=bool(completed), key=f"done{task_id}", on_change=set_done, args=(task_id,))
    late = not completed and due_date < date.today().isoformat()
    info.caption(f"{category} · {due_date}" + (" · late" if late else ""))
    button.button("✕", key=f"delete{task_id}", help="Delete", on_click=delete, args=(task_id,))

if tasks:
    counts = pd.Series([row[3] for row in tasks]).value_counts()
    st.plotly_chart(px.pie(values=counts.values, names=counts.index, title="Tasks by category", hole=0.5))
st.sidebar.caption("Made by [Muhammad Ibrahim Qasmi](https://ibrahimqasmi.com)")
