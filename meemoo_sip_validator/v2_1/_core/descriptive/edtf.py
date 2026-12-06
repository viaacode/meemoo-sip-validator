from edtf_validate.valid_edtf import (  # pyright: ignore[reportMissingTypeStubs]
    conformsLevel0,  # pyright: ignore[reportUnknownVariableType]
    conformsLevel1,  # pyright: ignore[reportUnknownVariableType]
)

from ..models import EDTF


def is_valid_edtf(text: str) -> bool:
    # EDTF levels 0 and 1, plus the level 2 value `XXXX-XX-XX` for a fully
    # unknown date. MODS has no xsi:type to pick a level, unlike dc+schema.
    return text == "XXXX-XX-XX" or conformsLevel1(text)  # pyright: ignore[reportUnknownVariableType]


def is_valid_mediahaven_edtf(edtf: EDTF) -> bool:
    match edtf.xsi_type:
        case "{http://id.loc.gov/datatypes/edtf/}EDTF-level0":
            return conformsLevel0(edtf.text)  # pyright: ignore[reportUnknownVariableType]
        case "{http://id.loc.gov/datatypes/edtf/}EDTF-level1":
            return conformsLevel1(edtf.text)  # pyright: ignore[reportUnknownVariableType]
        case "{http://id.loc.gov/datatypes/edtf/}EDTF-level2":
            return is_valid_edtf(edtf.text)
