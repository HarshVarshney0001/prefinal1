"""Smoke test: every step of run_pipeline runs without errors."""
import run_pipeline


def test_pipeline_runs_end_to_end(capsys):
    run_pipeline.main()  # any exception in any step fails the test
    out = capsys.readouterr().out
    for name, _ in run_pipeline.STEPS:
        assert name in out
    assert out.rstrip().endswith("Done")
