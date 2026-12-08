from unittest import TestCase

import pandas as pd

from resources.defineSamplingWindow import defineSamplingWindow


class TestSampling(TestCase):
    def test_integrated_sampling_with_fewer_than_two_targets(self):
        # example δ¹⁸O values at ages 14–18 kyr BP from LR04_benthic_stack.tsv.
        series = pd.Series(
            [4.28, 4.49, 4.75, 4.88, 5.02],
            index=[14.0, 15.0, 16.0, 17.0, 18.0],
        )
        # example violation cases
        target_options = {
            "zero in-range targets": [18.5, 20.5],
            "one in-range target": [16.5, 18.5],
        }
        # evaluate each
        for case, targets in target_options.items():
            sampled = defineSamplingWindow.sampling(series, targets, integrated=True)
            self.assertTrue(sampled.empty, f"Expected an empty result for {case}: {targets}")
