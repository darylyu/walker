# Sphinx configuration for the walker docs.
# https://www.sphinx-doc.org/en/master/usage/configuration.html

from importlib.metadata import version as _version

project = "walker"
author = "D. Yu"
copyright = "2014, D. Yu"
release = _version("walker")
version = release

extensions = ["sphinx.ext.autodoc", "sphinx.ext.viewcode"]
exclude_patterns = ["_build"]

html_theme = "alabaster"
