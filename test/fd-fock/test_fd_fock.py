"""Run the exact node checks with bin/light -- .venv/bin/pytest test/fd-fock."""

from check_fd_fock import run_checks


def test_fd_fock():
    run_checks()
