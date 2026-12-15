"""The Phare Bio challenge's blinded test split: 2,789 molecules, no labels.

It declares no training source. It is the prediction target, and it is also the reference the merge uses to
drop training molecules whose skeleton appears here.

Both tracks submit a prediction for every row of this file, even where the molecule has no measurement for
an endpoint: a submission is 2,789 rows with `SMILES` and `Molecule_Name` plus the endpoint columns, and the
column names are case-sensitive. Train and test were split by Taylor-Butina cluster (ECFP4, Tanimoto >= 0.35)
with whole clusters held out, so the test molecules are deliberately off-distribution.
"""

from selenocysteine.data_tools.dataset_spec import DatasetSpec
from selenocysteine.data_tools.fetchers import csv_from

URL = "hf://datasets/openadmet/pharebio-challenge-train-test/pharebio-challenge-TEST-BLINDED.csv"
FILE = "test.csv"

SPEC = DatasetSpec(
    name="test",
    group="challenge",
    description="Phare Bio blinded test split (2,789 molecules)",
    order=20,
    fetched=(FILE,),
    fetch=csv_from(URL, FILE),
)
