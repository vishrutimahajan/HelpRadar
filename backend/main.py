import os
import fastapi
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

firebase_credentials_path = os.getenv("FIREBASE_CREDENTIALS_PATH", "path/to/default/credentials.json")