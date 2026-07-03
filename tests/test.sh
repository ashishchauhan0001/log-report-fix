#!/bin/bash

# Ensure the Harbor-required log directory exists.
mkdir -p /logs/verifier

# Run pytest with CTRF report generation.
pytest /tests/test_outputs.py \
  --ctrf /logs/verifier/ctrf.json \
  -v -rA
rc=$?

# Write the reward to the path Harbor expects.
if [ $rc -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
