=========
Releasing
=========

How it works
------------

Releases are published to PyPI by GitHub Actions, not from your machine.
Pushing a tag like ``v0.1.2`` starts the Release workflow
(``.github/workflows/release.yml``), which:

1. Runs ruff and the tests.
2. Builds the source package and the wheel.
3. Stops if the tag doesn't match the version in ``walker/__init__.py``.
4. Uploads to PyPI using `Trusted Publishing
   <https://docs.pypi.org/trusted-publishers/>`_, so no API token is needed.

The version number lives in one place, ``__version__`` in
``walker/__init__.py``. The package version is read from there.

Making a release
----------------

1. Make sure ``main`` is up to date and CI is passing::

    $ git switch main
    $ git pull
    $ make lint test

2. Pick the new version. PyPI never accepts the same version twice, even
   if a release is deleted, so each release needs a new number.

3. Set ``__version__`` in ``walker/__init__.py`` to the new version.

4. Add an entry at the top of ``HISTORY.rst`` with the version, today's
   date, and a short list of changes::

    0.1.3 (2026-12-01)
    ---------------------

    * What changed.

5. Optionally, build and check the package locally::

    $ make dist
    $ uvx twine check --strict dist/*

6. Commit, tag, and push. The tag is ``v`` plus the version::

    $ git commit -am "Bump version to 0.1.3"
    $ git tag -a v0.1.3 -m "walker 0.1.3"
    $ git push origin main v0.1.3

7. Watch the Release workflow under the repository's Actions tab. When it
   finishes, check https://pypi.org/project/walker/.

If the workflow fails
---------------------

If it fails before the upload step, nothing was published. Fix the
problem, commit, then move the tag to the new commit and push it again::

    $ git tag -d v0.1.3
    $ git push origin :refs/tags/v0.1.3
    $ git tag -a v0.1.3 -m "walker 0.1.3"
    $ git push origin main v0.1.3

If the upload already happened, don't move the tag. Make a new release
with the next version number instead.
