"""Generate a seed."""

from ..hybs_comfy_api import io


class HYBS_Seed(io.ComfyNode):
    @classmethod
    def define_schema(cls) -> io.Schema:
        return io.Schema(
            node_id="HYBS_Seed",
            display_name="Seed (HYBS)",
            category="HYBS/SeedGenerator",
            essentials_category="Utilities/Seed",
            search_aliases=["seed generator", "random seed"],
            inputs=[
                io.Int.Input("seed", default=0, min=0, max=2**53 - 1, step=1,
                             control_after_generate="randomize", socketless=True,
                             tooltip="Seed to use for generation."),
            ],
            outputs=[io.Int.Output(display_name="seed", tooltip="Generated seed.")],
            description="Generate a seed.",
        )

    @classmethod
    def execute(cls, seed: int) -> io.NodeOutput:
        return io.NodeOutput(seed)


def store_seed(data):
    workflow = data.get("extra_data", {}).get("extra_pnginfo", {}).get("workflow")
    if not isinstance(workflow, dict):
        return data
    prompt = data.get("prompt", {})
    for node in workflow.get("nodes", []):
        if node.get("type") != "HYBS_Seed":
            continue
        entry = prompt.get(str(node.get("id")), {})
        if entry.get("class_type") != "HYBS_Seed":
            continue
        seed = entry.get("inputs", {}).get("seed")
        if type(seed) is not int:
            continue
        values = {"seed": seed, "control_after_generate": "fixed"}
        if isinstance(node.get("widgets_values"), dict):
            node["widgets_values"].update(values)
        else:
            node["widgets_values"] = [seed, "fixed"]
        if isinstance(node.get("widgets_values_named"), dict):
            node["widgets_values_named"].update(values)
    return data
