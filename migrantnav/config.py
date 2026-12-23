"""Shared settings. Connection details come from environment variables or .env."""
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"

load_dotenv(ROOT / ".env")

# Written back to the environment because langchain-neo4j reads it from there.
NEO4J_URI = os.environ.setdefault("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.environ.setdefault("NEO4J_USERNAME", "neo4j")
NEO4J_PASS = os.environ.get("NEO4J_PASSWORD")
if not NEO4J_PASS:
    raise RuntimeError("NEO4J_PASSWORD is not set. Copy .env.example to .env and set it.")
