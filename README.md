# Feast Feature Store (Diabetes Demo)

This repository contains a small Feast feature store example built around a
diabetes dataset. It includes feature definitions, local store configuration,
and a notebook that demonstrates feature usage.

## Repository layout

- `feast.ipynb` - walkthrough notebook for loading data and interacting with Feast.
- `diabetes.csv` - source dataset used in the demo.
- `feature_repo/` - Feast feature repository (definitions and store config).
  See `feature_repo/README.md` for Feast quickstart details.

## Getting started

1. Follow the Feast quickstart to install dependencies:
   https://docs.feast.dev/quickstart
2. Open `feast.ipynb` and run the notebook from the repo root.
3. Use the commands documented in `feature_repo/README.md` to apply and manage
   the feature store.

## Notes

- The demo uses local file and SQLite stores configured in
  `feature_repo/feature_repo/feature_store.yaml`.
