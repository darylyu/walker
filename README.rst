===============================
walker
===============================

.. image:: https://img.shields.io/pypi/v/walker.svg
    :target: https://pypi.org/project/walker/

.. image:: https://github.com/darylyu/walker/actions/workflows/ci.yml/badge.svg
    :target: https://github.com/darylyu/walker/actions/workflows/ci.yml


Walker executes the same command on multiple directories.

* Free software: BSD license
* Documentation: https://walker.readthedocs.org.

Installation
---------------

Walker needs Python 3.11 or newer. It can be installed from PyPI. ::

    $ pip install walker

Or, to install it as a standalone command-line tool::

    $ pipx install walker   # or: uv tool install walker

Usage
--------

Walker only gets the immediate children of the current directory.

To print the installed version, run ``walker --version``. This only works
as the first argument; anything after a command is passed to that command.

Here is an example of it showing showing the status of different
git repositories: ::

    $ walker git status
    
    walker: in /home/dyu/src/couchdb-lucene
    # On branch master
    nothing to commit (working directory clean)
    
    walker: in /home/dyu/src/dotfiles
    # On branch master
    # Changes not staged for commit:
    #   (use "git add <file>..." to update what will be committed)
    #   (use "git checkout -- <file>..." to discard changes in working directory)
    #
    #       modified:   gitignore_global
    #
    no changes added to commit (use "git add" and/or "git commit -a")
    
    walker: in /home/dyu/src/es
    fatal: Not a git repository (or any of the parent directories): .git

Here is another example of it showing disk usage: ::

    $ walker du -cksh

    walker: in /home/dyu/src/cookiecutter
    2.1M    .
    2.1M    total

    walker: in /home/dyu/src/couchdb-lucene
    145M    .
    145M    total

    walker: in /home/dyu/src/dotfiles
    588K    .
    588K    total

    walker: in /home/dyu/src/es
    245M    .
    245M    total
