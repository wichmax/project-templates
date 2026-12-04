import os
import sys

sys.path.insert(0, os.path.abspath("../.."))  # lets Sphinx find your code

project = "My Project"  # change per project
author = "Manun"

extensions = [
    "sphinx.ext.autodoc",   # reads docstrings from your code
    "sphinx.ext.napoleon",  # understands Google-style docstrings
]

html_theme = "alabaster"