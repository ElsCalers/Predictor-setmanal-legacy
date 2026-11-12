import base64
import pickle

from io import StringIO

import pandas as pd
import streamlit as st

from github import Github
from github.GithubException import UnknownObjectException


# =====================================================
# CONEXIÓN GITHUB
# =====================================================

def get_repo():
    """
    Obtiene el repositorio configurado
    en Streamlit Secrets.
    """

    token = st.secrets["GITHUB_TOKEN"]
    repo_name = st.secrets["GITHUB_REPO"]

    github = Github(token)

    return github.get_repo(repo_name)


# =====================================================
# DATAFRAMES (CSV)
# =====================================================

def save_dataframe(df: pd.DataFrame, filename: str):
    """
    Guarda un dataframe como CSV en GitHub.
    """

    repo = get_repo()

    path = f"data/{filename}"

    csv_content = df.to_csv()

    try:

        existing_file = repo.get_contents(path)

        repo.update_file(
            path=path,
            message=f"Update {filename}",
            content=csv_content,
            sha=existing_file.sha
        )

    except UnknownObjectException:

        repo.create_file(
            path=path,
            message=f"Create {filename}",
            content=csv_content
        )


def load_dataframe(filename: str) -> pd.DataFrame:
    """
    Carga un 
