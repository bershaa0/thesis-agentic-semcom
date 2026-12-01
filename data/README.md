# NASA C-MAPSS FD001

The canonical run-to-failure training file is `data/train_FD001.txt`.
The truncated `data/test_FD001.txt` and its `data/RUL_FD001.txt` are reserved for separately authorised secondary checks.

From the repository root, verify the default configuration resolves the canonical training file:

```bash
python -m thesis_lab.data --config configs/default.yaml
```

The check reports the file's size and verifies its SHA-256. It does not parse trajectories or produce training labels. The predictor uses the same identity check when loading authorised engine IDs through `RunToFailureData.from_fd001`.
