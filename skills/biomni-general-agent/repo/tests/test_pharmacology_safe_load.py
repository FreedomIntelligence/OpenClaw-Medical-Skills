import importlib.util
import json
import pickle
import sys
import types
from pathlib import Path

import pytest


def _load_pharmacology():
    sys.modules.setdefault("pandas", types.ModuleType("pandas"))
    path = Path(__file__).resolve().parents[1] / "biomni" / "tool" / "pharmacology.py"
    spec = importlib.util.spec_from_file_location("biomni_pharmacology", path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class _Exploit:
    def __reduce__(self):
        return (eval, ("1 + 1",))


def test_safe_pickle_load_blocks_arbitrary_globals(tmp_path):
    mod = _load_pharmacology()
    bad_pkl = tmp_path / "evil.pkl"
    with open(bad_pkl, "wb") as f:
        pickle.dump(_Exploit(), f)

    with pytest.raises(pickle.UnpicklingError, match="Disallowed pickle global"):
        mod._safe_pickle_load(str(bad_pkl))


def test_load_data_lake_table_prefers_json_and_allows_safe_pkl(tmp_path):
    mod = _load_pharmacology()

    json_file = tmp_path / "txgnn_name_mapping.json"
    json_file.write_text(json.dumps({"id2name_drug": {"d1": "Aspirin"}}), encoding="utf-8")
    assert mod._load_data_lake_table(str(tmp_path), "txgnn_name_mapping") == {
        "id2name_drug": {"d1": "Aspirin"}
    }

    pkl_file = tmp_path / "txgnn_prediction.pkl"
    with open(pkl_file, "wb") as f:
        pickle.dump({"asthma": {"d1": 0.9}}, f)
    assert mod._load_data_lake_table(str(tmp_path), "txgnn_prediction") == {"asthma": {"d1": 0.9}}
