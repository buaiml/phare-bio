"""The Phare Bio challenge's hERG track: percent inhibition at 10 uM, the label the scored tier comes from.

The challenge's second leaderboard asks for `hERG_Tier`, a three-class label ranked on Matthews correlation
coefficient. The tier is a thresholding of the same `hERG_Inhibition` measurement the train split ships:

    tier 0   < 30% inhibition
    tier 1   30-70%
    tier 2   >= 70%

So the head here is the continuous measurement, and a submission is produced by cutting a prediction at 30
and 70. That is on purpose: `Source.task="classification"` in this framework means 0/1 labels, which a
three-class target is not, and regressing the percentage keeps the ordering the metric rewards.

It is its own dataset rather than a second source on `train` because the scored dataset may declare exactly
one training source. It fetches the same challenge CSV under its own name, so `se data remove train` does
not take the hERG labels with it.
"""

from selenocysteine.data_tools.dataset_spec import DatasetSpec, Source
from selenocysteine.data_tools.fetchers import csv_from

URL = "hf://datasets/openadmet/pharebio-challenge-train-test/pharebio-challenge-TRAIN.csv"
FILE = "herg_train.csv"

SPEC = DatasetSpec(
    name="herg_train",
    group="challenge",
    description="Phare Bio hERG train split (% inhibition at 10 uM; tiers cut at 30% and 70%)",
    order=12,
    fetched=(FILE,),
    fetch=csv_from(URL, FILE),
    # The hERG track's own scored dataset, so `se run` can be pointed at it: `CHALLENGE_DATASET=herg_train`.
    # Two datasets now declare scored=True, so the variable must always be set; .env pins it to `train`,
    # which keeps a bare `se run` on the regression track.
    scored=True,
    targets=("hERG_Inhibition",),
    blind="test",
    sources={
        "herg": Source(
            kind="inhouse",
            heads=[(r"^(hERG_Inhibition)$", "{}")],
            description="hERG percent inhibition at 10 uM, the classification track's underlying measurement",
        ),
    },
)
