import os
from supabase import create_client, Client

url: str = ""
key: str = ""
supabase: Client = create_client(url, key)
