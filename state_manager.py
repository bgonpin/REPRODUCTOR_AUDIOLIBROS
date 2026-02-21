import json
import os
from pathlib import Path

class StateManager:
    def __init__(self):
        self.config_dir = Path.home() / ".config" / "reproductor_audiolibros"
        self.config_dir.mkdir(parents=True, exist_ok=True)
        self.state_file = self.config_dir / "state.json"
        self.state = self.load_state()

    def load_state(self):
        if self.state_file.exists():
            try:
                with open(self.state_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading state: {e}")
        return {"last_file": None, "position": 0, "volume": 50, "history": []}

    def save_state(self, file_path=None, position=0, volume=50):
        if file_path:
            self.state["last_file"] = file_path
            if file_path not in self.state["history"]:
                self.state["history"].insert(0, file_path)
                self.state["history"] = self.state["history"][:10]  # Keep last 10
        self.state["position"] = position
        self.state["volume"] = volume
        
        try:
            with open(self.state_file, 'w') as f:
                json.dump(self.state, f, indent=4)
        except Exception as e:
            print(f"Error saving state: {e}")

    def get_last_file(self):
        return self.state.get("last_file")

    def get_last_position(self):
        return self.state.get("position", 0)
    
    def get_volume(self):
        return self.state.get("volume", 50)
