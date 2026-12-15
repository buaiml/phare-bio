"""The Phare Bio train split as measured: censoring modifiers and InChIKeys kept.

Five more molecules than `train` (6,514 against 6,509), the same endpoints, plus one `{endpoint}_modifier`
column saying whether a value is exact or a bound (`<`, `>`, `=`) and an `INCHIKEY` column.

It declares no training source: the labels are already in `train`, and this is for inspecting or filtering
censored measurements -- a clearance reported as `> 200` is not the same observation as one measured at 200,
and a model fit on the curated table is fitting it as though it were.
"""

from selenocysteine.data_tools.dataset_spec import DatasetSpec
from selenocysteine.data_tools.fetchers import csv_from

URL = "hf://datasets/openadmet/pharebio-challenge-train-test/pharebio-challenge-TRAIN_raw.csv"
FILE = "train_raw.csv"

SPEC = DatasetSpec(
    name="train_raw",
    group="challenge",
    description="Phare Bio train split with censoring modifiers and InChIKeys",
    order=15,
    fetched=(FILE,),
    fetch=csv_from(URL, FILE),
)
