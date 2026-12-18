#!/bin/bash
set -eu

cd "$(dirname "$0")/.."

output_dir=$(mktemp -d)

trap 'rm -rf "$output_dir"' EXIT

docker run --rm \
    -v "$(pwd)/data:/input:ro" \
    -v "$output_dir:/output" \
    calculator:ci \
    python3 batch_runner.py /input/smoke.csv /output/smoke-results.csv

test -f "$output_dir/smoke-results.csv"

diff --strip-trailing-cr \
    data/smoke-expected.csv \
    "$output_dir/smoke-results.csv"

echo "Smoke check passed: output matches expected results."
