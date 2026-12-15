"""How far Android's boot has got. Our service in Android starts late in the boot, so only the
last steps are left by the time it answers.
"""

from recess import constants
from recess.android.agent import AgentState


def progress(state: AgentState) -> int:
    if state.pcs_ready:
        return constants.BOOT_PROGRESS_PCS_SERVICES
    return constants.BOOT_PROGRESS_SYSTEM_SERVICES
