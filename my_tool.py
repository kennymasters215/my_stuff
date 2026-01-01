from typing import Optional

class Tool:
    def __init__(self):
        self.name = "my_tool"  # Change this to whatever name you want
        self.description = "A simple self-contained tool"

    async def run(self, input: Optional[str] = None):
        # Replace this logic with whatever you want your tool to do
        return {
            "result": f"You sent: {input}"
        }

