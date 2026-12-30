"""ComfyUI-hybs-nodes extension entrypoint."""

from .hybs_comfy_api import ComfyExtension, io

print('[HYBS]["Extension"] __init__.py import start')

WEB_DIRECTORY = "./web"

# v3 nodes
from .nodes.hybs_resolution_selector import HYBS_ResolutionSelector
from .nodes.hybs_random_resolution_selector import HYBS_RandomResolutionSelector
from .nodes.hybs_seed_list_generator import HYBS_SeedListGenerator
from .nodes.hybs_seed import HYBS_Seed, store_seed
from .nodes.hybs_conditional_lora_loader import HYBS_ConditionalLoRALoader
from .nodes.hybs_load_lora import HYBS_LoadLoRA, HYBS_LoadLoRAStack, HYBS_LoadLoRASVDMerge
from .nodes.hybs_diffusion_model_list import HYBS_DiffusionModelList
from .nodes.hybs_lora_list import HYBS_LoRAList
from .nodes.hybs_double_list import HYBS_DoubleList
from .nodes.hybs_int_list import HYBS_IntList
from .nodes.hybs_load_image_prompt_metadata import (
    HYBS_LoadImagePromptMetadata,
    HYBS_LoadImagePromptMetadataAdvance,
)
from .nodes.hybs_group_bypasser_nodes import (
    HYBS_GroupBypasser_Parent,
    HYBS_GroupBypasser_Child,
    HYBS_GroupBypasser_Panel,
)

class HybsNodesExtension(ComfyExtension):
    """Comfy extension wrapper for HYBS custom nodes."""

    async def get_node_list(self) -> list[type[io.ComfyNode]]:
        return [
            HYBS_ResolutionSelector,
            HYBS_RandomResolutionSelector,
            HYBS_SeedListGenerator,
            HYBS_Seed,
            HYBS_ConditionalLoRALoader,
            HYBS_LoadLoRA,
            HYBS_LoadLoRAStack,
            HYBS_LoadLoRASVDMerge,
            HYBS_DiffusionModelList,
            HYBS_LoRAList,
            HYBS_DoubleList,
            HYBS_IntList,
            HYBS_LoadImagePromptMetadata,
            HYBS_LoadImagePromptMetadataAdvance,
            HYBS_GroupBypasser_Parent,
            HYBS_GroupBypasser_Child,
            HYBS_GroupBypasser_Panel,
        ]


async def comfy_entrypoint() -> ComfyExtension:
    from server import PromptServer

    PromptServer.instance.add_on_prompt_handler(store_seed)
    return HybsNodesExtension()
