# Sourced by the hooks in this directory: selects a working Python 3 interpreter.
#
# Each candidate is probed instead of trusted from PATH. On Windows, `python3`
# and `python` can be Microsoft Store stubs that only print an install hint,
# while the `py` launcher reaches the real installation.
# PYTHONUTF8=1 keeps file and subprocess I/O in UTF-8 regardless of the
# platform's ANSI code page, so emoji signatures and policy files decode intact.

PYTHON=""
for candidate in python3 "py -3" python; do
  if $candidate -c "import sys; sys.exit(sys.version_info < (3, 9))" >/dev/null 2>&1; then
    PYTHON="$candidate"
    break
  fi
done

if [ -z "$PYTHON" ]; then
  echo "git hook: no working Python >= 3.9 found (tried: python3, py -3, python)" >&2
  exit 1
fi

export PYTHONUTF8=1
