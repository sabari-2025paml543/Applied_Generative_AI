import yaml
import os
from typing import Dict, Any

class PromptRegistry:
    def __init__(self, base_dir="repo/registry/prompts"):
        self.base_dir = base_dir

    def load_prompt(self, name: str, version: str) -> Dict[str, Any]:
        path = os.path.join(self.base_dir, f"{name}_v{version}.yaml")
        with open(path, "r") as f:
            return yaml.safe_load(f)

    def render(self, name: str, version: str, **kwargs) -> str:
        data = self.load_prompt(name, version)
        user_text = data["user_template"].format(**kwargs)
        return f"System: {data['system_instruction']}\n\nUser: {user_text}"