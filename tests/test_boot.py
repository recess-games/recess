"""Android's boot progress, at the steps our service in Android can tell."""

import pytest

from recess.android import boot
from recess.android.agent import AgentState


@pytest.mark.parametrize("pcs_ready, percent", [(False, 90), (True, 94)])
def test_progress_is_the_official_percentage_of_the_step(pcs_ready, percent):
    state = AgentState(False, pcs_ready, "", "", (), ())
    assert boot.progress(state) == percent
