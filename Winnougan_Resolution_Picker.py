import nodes
import re

RESOLUTION_LIST = [
    "────────── 1024 ──────────",
    "1024x1024 (1:1)",
    "1152x896 (9:7)",
    "896x1152 (7:9)",
    "1152x864 (4:3)",
    "864x1152 (3:4)",
    "1248x832 (3:2)",
    "832x1248 (2:3)",
    "1280x720 (16:9)",
    "720x1280 (9:16)",
    "1344x576 (21:9)",
    "576x1344 (9:21)",

    "────────── 1280 ──────────",
    "1280x1280 (1:1)",
    "1440x1120 (9:7)",
    "1120x1440 (7:9)",
    "1472x1104 (4:3)",
    "1104x1472 (3:4)",
    "1536x1024 (3:2)",
    "1024x1536 (2:3)",
    "1536x864 (16:9)",
    "864x1536 (9:16)",
    "1680x720 (21:9)",
    "720x1680 (9:21)",

    "────────── 1536 ──────────",
    "1536x1536 (1:1)",
    "1728x1344 (9:7)",
    "1344x1728 (7:9)",
    "1728x1296 (4:3)",
    "1296x1728 (3:4)",
    "1872x1248 (3:2)",
    "1248x1872 (2:3)",
    "2048x1152 (16:9)",
    "1152x2048 (9:16)",
    "2016x864 (21:9)",
    "864x2016 (9:21)",
]


class WinnouganResolutionPicker:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "use_custom": ("BOOLEAN", {"default": False}),
                "resolution": (RESOLUTION_LIST,),
                "custom_width": ("INT", {"default": 1024, "min": 64, "max": 8192, "step": 8}),
                "custom_height": ("INT", {"default": 1024, "min": 64, "max": 8192, "step": 8}),
                "batch_size": ("INT", {"default": 1, "min": 1, "max": 16}),
            }
        }

    RETURN_TYPES = ("LATENT", "INT", "INT")
    RETURN_NAMES = ("latent", "width", "height")
    FUNCTION = "pick"
    CATEGORY = "latent/Winnougan"

    def pick(self, use_custom, resolution, custom_width, custom_height, batch_size):
        
        # ✅ Use manual input
        if use_custom:
            width = custom_width
            height = custom_height

        else:
            # ✅ Use preset dropdown
            match = re.match(r"^(\d+)x(\d+)", resolution)

            if not match:
                width, height = 512, 512
            else:
                width = int(match.group(1))
                height = int(match.group(2))

        latent = nodes.EmptyLatentImage().generate(
            width=width,
            height=height,
            batch_size=batch_size
        )[0]

        return (latent, width, height)


# ✅ REQUIRED for ComfyUI + GitHub distribution
NODE_CLASS_MAPPINGS = {
    "WinnouganResolutionPicker": WinnouganResolutionPicker
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "WinnouganResolutionPicker": "🎬 Winnougan Resolution Picker (Custom + Presets)"
}