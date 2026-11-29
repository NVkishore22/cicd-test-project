# CI/CD reliability test repository
Controlled fixture for testing a separate reliability system. Not a real-world training dataset.

1. Create a new GitHub repository and upload all files, including .github/workflows/ci.yml (use Git if possible).
2. Open Actions > CI Test Scenarios > Run workflow. Select each scenario separately.
3. Use your repository owner/name and read-only PAT in the reliability dashboard. Collect completed runs and inspect logs.
4. For genuine pre-build prediction, integrate your reliability system's prediction job before build and its exact-run completion collector separately. This fixture does not include your ML model or database integration.

Expected: success passes; test_failure fails an assertion; dependency_failure fails package resolution; configuration_failure raises a configuration error; timeout exceeds the job's three-minute limit. GitHub may report timeout as cancelled; inspect job evidence and retain unknown labels when ambiguous. Actual hosted execution has not been verified.

Duplicate fixtures: src/calculator.py and src/calculator_copy.py are byte-identical; src/similar.py has similar function bodies. Exclude these intentionally duplicated files from production quality metrics.

Local: python -m pip install pytest==8.3.5; python -m pytest -q. PowerShell failure test: $env:SCENARIO='test_failure'; python -m pytest -q; Remove-Item Env:SCENARIO.
