"""Maximgrad fork: LLM config from environment. Key never lives in the repo.
Set GEMINI_API_KEY as a Codespaces secret (see LAUNCH.md)."""
import os

openai_api_key = os.environ.get("GEMINI_API_KEY", "")
# gemini-2.0-flash shut down 2026-06-01; 3.5-flash-lite is a current free-tier
# stable model (checked 2026-12-24). Override with GEMINI_MODEL if it retires.
llm_model = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
llm_base_url = os.environ.get(
    "LLM_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai/")
embedding_model = os.environ.get("GEMINI_EMBEDDING_MODEL", "gemini-embedding-001")

# Restored paths (lost in Gemini patch): storage lives in frontend_server.
fs_storage = "../../environment/frontend_server/storage"
fs_temp_storage = "../../environment/frontend_server/temp_storage"
env_matrix = "../../environment/frontend_server/static_dirs/assets/the_ville/matrix"
env_retrieved = "../../environment/frontend_server/static_dirs/assets/the_ville/matrix/retrieved"

debug = False  # restored: lost in Gemini patch, cognitive modules import it
collision_block_id = "32125"  # restored: value in collision_maze.csv
