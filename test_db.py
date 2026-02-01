from db import supabase

data = supabase.table("users").select("*").execute()
print(data)