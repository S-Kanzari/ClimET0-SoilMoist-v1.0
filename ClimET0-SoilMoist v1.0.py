import pandas as pd
import requests
import os
import numpy as np
import time

# ==========================================
# 1. CONFIGURATION
# ==========================================
INPUT_FILE = 'locations.xlsx'      
OUTPUT_FOLDER = 'Climate_Soil_Results'
START_DATE = "20020101"            
END_DATE = "20221231"

if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)

# ==========================================
# 2. CALCULATION FUNCTIONS
# ==========================================
def calculate_ra(lat, doy):
    """Calculates Extraterrestrial Radiation (Ra) in mm/day"""
    lat_rad = np.radians(lat)
    dr = 1 + 0.033 * np.cos(2 * np.pi * doy / 365)
    declination = 0.409 * np.sin(2 * np.pi * doy / 365 - 1.39)
    ws = np.arccos(-np.tan(lat_rad) * np.tan(declination))
    ra_mj = (24 * 60 / np.pi) * 0.0820 * dr * (
        ws * np.sin(lat_rad) * np.sin(declination) + 
        np.cos(lat_rad) * np.cos(declination) * np.sin(ws)
    )
    return ra_mj / 2.45

def get_nasa_data(lat, lon):
    """Fetches all climate and soil parameters"""
    url = "https://power.larc.nasa.gov/api/temporal/daily/point"
    # Parameters for: Temp, Precip, Wind, Humidity, Soil Moisture (3 depths), Soil Temp
    params = {
        "parameters": "T2M_MAX,T2M_MIN,T2M,PRECTOTCORR,WS2M,RH2M,GWETTOP,GWETROOT,GWETPROF,TS",
        "community": "AG",
        "longitude": lon,
        "latitude": lat,
        "start": START_DATE,
        "end": END_DATE,
        "format": "JSON"
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        return response.json()['properties']['parameter']
    except Exception as e:
        print(f"   ! Error at {lat}, {lon}: {e}")
        return None

# ==========================================
# 3. PROCESSING
# ==========================================
def main():
    try:
        df_locations = pd.read_excel(INPUT_FILE)
    except Exception:
        print(f"Error: Ensure '{INPUT_FILE}' exists in this folder.")
        return

    print(f"Processing {len(df_locations)} locations...")

    for index, row in df_locations.iterrows():
        name = str(row['location_name']).strip().replace(" ", "_")
        lat, lon = row['latitude'], row['longitude']
        
        print(f"[{index+1}/{len(df_locations)}] Downloading: {name}...")
        
        data = get_nasa_data(lat, lon)
        if data:
            df = pd.DataFrame(data)
            df.index = pd.to_datetime(df.index)
            
            # ET0 Calculation
            df['DOY'] = df.index.dayofyear
            df['Ra'] = df['DOY'].apply(lambda x: calculate_ra(lat, x))
            df['ET0_Samani'] = (0.0023 * df['Ra'] * (df['T2M'] + 17.8) * np.sqrt(np.maximum(df['T2M_MAX'] - df['T2M_MIN'], 0)))
            
            # Renaming to human-readable headers
            df = df.rename(columns={
                'T2M_MAX': 'Temp_Max_C',
                'T2M_MIN': 'Temp_Min_C',
                'T2M': 'Temp_Avg_C',
                'TS': 'Soil_Temp_Surface_C',
                'PRECTOTCORR': 'Precip_mm',
                'WS2M': 'Wind_Speed_2m_ms',
                'RH2M': 'Humidity_pct',
                'GWETTOP': 'Soil_Moisture_0-5cm',
                'GWETROOT': 'Soil_Moisture_0-100cm',
                'GWETPROF': 'Soil_Moisture_Profile'
            })
            
            # Select and organize final columns
            cols = ['Temp_Max_C', 'Temp_Min_C', 'Temp_Avg_C', 'Soil_Temp_Surface_C',
                    'Precip_mm', 'Wind_Speed_2m_ms', 'Humidity_pct', 
                    'Soil_Moisture_0-5cm', 'Soil_Moisture_0-100cm', 'Soil_Moisture_Profile',
                    'ET0_Samani']
            
            df[cols].to_excel(os.path.join(OUTPUT_FOLDER, f"{name}_Full_Report.xlsx"))
            time.sleep(0.5)

    print(f"\nFinished! Look in the '{OUTPUT_FOLDER}' folder.")

if __name__ == "__main__":
    main()