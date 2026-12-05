from pysetup.constants import EIP8321

from .base import BaseSpecBuilder


class EIP8321SpecBuilder(BaseSpecBuilder):
    fork: str = EIP8321

    @classmethod
    def imports(cls, preset_name: str):
        return f"""

from eth_consensus_specs.gloas import {preset_name} as gloas
"""

    @classmethod
    def deprecate_functions(cls) -> set[str]:
        return {
            "upgrade_to_gloas",
        }
