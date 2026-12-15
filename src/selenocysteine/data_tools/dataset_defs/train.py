"""The Phare Bio challenge's train split: the four scored ADMET endpoints.

The OpenADMET x Phare Bio ADMET Blind Challenge has two independent tracks with their own leaderboards.
This is the regression track: four endpoints predicted for every test molecule, ranked on macro-averaged
relative absolute error (MA-RAE) against a mean predictor. The hERG classification track is a separate
dataset, `herg_train`, because the scored dataset may declare only one training source.

The endpoints, in the challenge's reporting order:

  HLM_CLint           human liver microsomal clearance, uL/min/mg   leaderboard scores log10
  MDCK-MDR1_Papp      A-to-B permeability with elacridar, 1e-6 cm/s leaderboard scores log10
  PPB_fu              fraction unbound in 10% human plasma          leaderboard scores log10
  RPTEC_Cytotoxicity  % cell death at 10 uM                         leaderboard scores linearly

The heads here train on the linear values as shipped, which is what the submission file wants back. Three
of the four are scored on log10, so a run that cares about the leaderboard metric should transform those
labels itself rather than rely on `log10p1` here: `PPB_fu` is a fraction, where `log10(x + 1)` is close to
linear and not the transform the scorer applies.

Coverage is sparse and uneven: most molecules carry only some of the four, and the merge keeps a row as
long as one head is present.

One thing the submission validator will catch: it rejects a non-positive value in any of the three log10
endpoints, and a model fit on linear labels does predict small negatives for `MDCK-MDR1_Papp` and `PPB_fu`
near the bottom of their range. Clip them to a small positive floor before submitting, or fit the log and
exponentiate.
"""

from selenocysteine.data_tools.dataset_spec import DatasetSpec, Source
from selenocysteine.data_tools.fetchers import csv_from

URL = "hf://datasets/openadmet/pharebio-challenge-train-test/pharebio-challenge-TRAIN.csv"
FILE = "train.csv"

TARGETS = ("HLM_CLint", "MDCK-MDR1_Papp", "PPB_fu", "RPTEC_Cytotoxicity")

SPEC = DatasetSpec(
    name="train",
    group="challenge",
    description="Phare Bio ADMET train split (HLM CLint, MDCK-MDR1 Papp, PPB fu, RPTEC cytotoxicity)",
    order=10,
    fetched=(FILE,),
    fetch=csv_from(URL, FILE),
    # The scored dataset: `datasets.challenge()` resolves to this, and every evaluator reads its targets,
    # columns and blind set from here instead of holding its own copy.
    scored=True,
    targets=TARGETS,
    blind="test",
    sources={
        "challenge": Source(
            kind="inhouse",
            heads=[(r"^(" + "|".join(TARGETS) + r")$", "{}")],
            description="scored heads: the four Phare Bio ADMET endpoints (always included)",
        ),
    },
)
