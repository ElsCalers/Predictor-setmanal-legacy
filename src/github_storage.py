import pickle
import pandas as pd
import streamlit as st

from io import StringIO, BytesIO
from github import Github


def get_repo():

    token = st.secrets["GITHUB_TOKEN"]

    repo_name = st.secrets["GITHUB_REPO"]

    g = Github(token)

    return g.get_repo(repo_name)


# ==========================================
# CSV
# ==========================================

def save_dataframe(df, filename):

    repo = get_repo()

    path = f"data/{filename}"

    content = df.to_csv()

    try:

        existing = repo.get_contents(path)

        repo.update_file(
            path=path,
            message=f"update {filename}",
            content=content,
            sha=existing.sha
        )

    except Exception:

        repo.create_file(
            path=path,
            message=f"create {filename}",
            content=content
        )


def load_dataframe(filename):

    repo = get_repo()

    path = f"data/{filename}"

    file = repo.get_contents(path)

    csv_content = file.decoded_content.decode()

    return pd.read_csv(
        StringIO(csv_content),
        index_col=0,
        parse_dates=True
    )


# ==========================================
# MODELOS
# ==========================================

def save_model(model, filename):

    repo = get_repo()

    path = f"models/{filename}"

    model_bytes = pickle.dumps(model)

    content = model_bytes.decode(
        "latin1"
    )

    try:

        existing = repo.get_contents(path)

        repo.update_file(
            path=path,
            message=f"update {filename}",
            content=content,
            sha=existing.sha
        )

    except Exception:

        repo.create_file(
            path=path,
            message=f"create {filename}",
            content=content
        )


def load_model(filename):

    repo = get_repo()

    path = f"models/{filename}"

    file = repo.get_contents(path)

    model_bytes = file.decoded_content

    return pickle.loads(model_bytes)
