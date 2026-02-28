import pandas as pd

files = ["api_data_aadhar_biometric_0_500000.csv",
    "api_data_aadhar_biometric_500000_1000000.csv",
      "api_data_aadhar_biometric_1000000_1500000.csv",
      "api_data_aadhar_biometric_1500000_1861108.csv"]

df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
# --- STEP 0: State Column ko Safai (Clean) karein ---
df["state_cleaned"] = df["state"].str.lower().str.strip()
print("total rows before fixing states:", len(df["state_cleaned"].unique()))
print(df["state"])

fix_map = {
    "orissa": "odisha",
    "pondicherry": "puducherry",

    "west bangal": "west bengal",
    "westbengal": "west bengal",
    "west  bengal": "west bengal",

    "jammu & kashmir": "jammu and kashmir",

    "tamilnadu": "tamil nadu",

    "chhatisgarh": "chhattisgarh",

    "uttaranchal": "uttarakhand",

    "andaman & nicobar islands": "andaman and nicobar islands",

    "dadra & nagar haveli": "dadra and nagar haveli and daman and diu",
    "daman and diu": "dadra and nagar haveli and daman and diu",
    "daman & diu": "dadra and nagar haveli and daman and diu",
    "dadra and nagar haveli": "dadra and nagar haveli and daman and diu",
    "the dadra and nagar haveli and daman and diu": "dadra and nagar haveli and daman and diu",

    "100000": None
}
df["state_cleaned"] = df["state_cleaned"].replace(fix_map)
df = df[~df["state_cleaned"].isnull()]
print("total rows after fixing states:", len(df["state_cleaned"].unique()))
print(sorted(df.state_cleaned.unique()))


# --- STEP 1: Columns ko Vyavasthit (Organize) karein ---
# Kyunki ab hamare paas 'state_cleaned' hai, purane gande 'state' column ko hata dete hain
# Aur 'state_cleaned' ka naam wapas 'state' rakh dete hain
df = df.drop(columns=['state']) 
df = df.rename(columns={'state_cleaned': 'state'})

# --- STEP 2: Duplicate Rows hatayein ---
# Kai baar data merge karte waqt same entry do baar aa jati hai
initial_count = len(df)
df = df.drop_duplicates()
print(f"Removed {initial_count - len(df)} duplicate rows")

# --- STEP 3: Baki Columns mein Missing Values (NaN) check karein ---
# Agar kisi aur column mein data missing hai to use hata dein ya fill karein
# Option A: Jin rows mein koi bhi data missing hai unhe uda dein (Strict Cleaning)
df = df.dropna() 

# Option B: Agar numbers missing hain to unhe 0 se bhar dein (Optional - zaroorat hone par hi use karein)
# df = df.fillna(0)

print("Total rows after full cleaning:", len(df))

# --- STEP 4: Data Types Fix karein (Zaroori) ---
# Example: Agar 'Aadhar Generated' column text mein hai to use number banayein
# Niche check karein ki aapke numeric columns actually numeric hain ya nahi
# df['Aadhar Generated'] = pd.to_numeric(df['Aadhar Generated'], errors='coerce')

# --- STEP 5: Clean Data ko Save karein (Sheet/Excel ke liye) ---
# Ye step sabse zaroori hai taaki aap isse chart bana sakein
df.to_csv("aadhar_data_biomatric_final_clean.csv", index=False)
print("Clean file saved as 'aadhar_data_biomatric_final_clean.csv'")