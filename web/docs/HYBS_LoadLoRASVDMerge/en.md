# Load LoRA SVD Merge

Connect MODEL, CLIP, or both. Select at least two distinct LoRAs using the folder browser. The first two rows default to 0.5 each. For three inputs, try 0.5, 0.3 and 0.2.

Each ratio must be between 0 and 1. Enabled, selected rows with a positive ratio must total exactly 1.0 or execution fails. OFF, NONE and zero-ratio rows do not count. Added rows start at zero.

The node combines alpha-scaled layer deltas using the specified ratios, then applies CPU SVD and retains up to the highest input rank per layer. Layers present in only one input retain their specified ratio. The merged patches are applied in memory to the connected targets. Standard LoRA factors are supported. Unsupported patches such as DoRA or LoCon with a middle tensor raise an error.
