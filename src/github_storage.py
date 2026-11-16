import base64
import pickle
from io import StringIO

import pandas as pd
import streamlit as st

from github import Github
from github.GithubException import UnknownObjectException


def get_repo():

    token = st.secrets["GITHUB_TOKEN"]
    repo_name = st.secrets["GITHUB_REPO"]

    github = Github(token)

    return github.get_repo(repo_name)


# ==================================================
# DATAFRAMES
# ==================================================

def save_dataframe(df, filename):

    repo = get_repo()

    path = f"data/{filename}"

    csv_content = df.to_csv()

    try:

        existing = repo.get_contents(path)

        repo.update_file(
            path=path,
            message=f"Update {filename}",
            content=csv_content,
            sha=existing.sha
        )

    except UnknownObjectException:

        repo.create_file(
            path=path,
            message=f"Create {filename}",
            content=csv_content
        )


def load_dataframe(filename):

    repo = get_repo()

    path = f"data/{filename}"

    file = repo.get_contents(path)

    csv_content = file.decoded_content.decode("utf-8")

    return pd.read_csv(
        StringIO(csv_content),
        index_col=0,
        parse_dates=True
    )


# ==================================================
# MODELOS
# ==================================================

def save_model(model, filename):

    repo = get_repo()

    path = f"models/{filename}"

    st.write("Guardando:", path)

    model_bytes = pickle.dumps(model)

    encoded = base64.b64encode(
        model_bytes
    ).decode("utf-8")

    try:

        existing = repo.get_contents(path)

        repo.update_file(
            path=path,
            message=f"Update {filename}",
            content=encoded,
            sha=existing.sha
        )

    except Exception as e:

        st.write("Excepción:", type(e).__name__)
        st.write("Mensaje:", str(e))
        
        repo.create_file(
            path=path,
            message=f"Create {filename}",
            content=encoded
        )


def load_model(filename):

    repo = get_repo()
    st.write(type("después de repo")    
             
    path = f"models/{filename}"
    st.write(type("después de path")
             
    file = repo.get_contents(path)

    st.write(type(file.decoded_content))
    
    content = file.decoded_content

    if isinstance(content, bytes):
        content = content.decode("ascii")

    model_bytes = base64.b64decode(
        content
    )

    return pickle.loads(
        model_bytes
    )

