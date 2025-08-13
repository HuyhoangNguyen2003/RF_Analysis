import pandas as pd
from haversine import haversine, Unit
import math
import random 

# -- Simulation -- #

route_points = [(10.7769, 106.6954), (10.7772, 106.6958), (10.7775, 106.6962),
    (10.7778, 106.6966), (10.7781, 106.6970), (10.7784, 106.6974),
    (10.7787, 106.6978), (10.7790, 106.6982), (10.7793, 106.6986),
    (10.7796, 106.6990), (10.7799, 106.6994), (10.7802, 106.6998)
    ]
    
cell_towers = [
{'id': 'eNodeB_1', 'lat': 10.7780, 'lon': 106.6960, 'power_dBm': 46},
    {'id': 'eNodeB_2', 'lat': 10.7795, 'lon': 106.7005, 'power_dBm': 45},
    {'id': 'eNodeB_3', 'lat': 10.7750, 'lon': 106.6975, 'power_dBm': 44}
    ]
    
NOISE_FLOOR_DBM = -110 #Noise

def dbm_to_mw(dbm):
    """Convert from dBm (log) to miliwatts (linear)"""
    return 10 ** (dbm / 10) 
def mw_to_dbm(mw):
    """Convert from miliwave (linear) sang dbm (log)"""
    return 10 * math.log10(mw)
def calculate_path_loss(distance_km):
    """Simple Path loss Model"""
    C = 10 # path loss at 1 km
    gamma = 3.5 # path loss constant 
    if distance_km == 0:
        return 0
    return C * math.log10(distance_km) + 30

def calculate_rsrp(tx_power_dBm, distance_km):
    """Calculate RSRP base on transmit power and path loss"""
    path_loss = calculate_path_loss(distance_km)
    return tx_power_dBm - path_loss
    
## -- Main loop -- ##

drive_test_results = []
print("Bat dau tao du lieu mo phong Drive test")

for point in route_points: 
    point_lat, point_lon = point
    
    received_signals = []
    for tower in cell_towers: 
        distance = haversine(point, (tower['lat'], tower['lon']), unit = Unit.KILOMETERS)
        rsrp = calculate_rsrp(tower ['power_dBm'], distance)
        received_signals.append({'id': tower['id'], 'rsrp_dBm': rsrp})
        
    serving_cell = max(received_signals, key = lambda x: x['rsrp_dBm'])

    serving_cell = max(received_signals, key = lambda x: x['rsrp_dBm'])

    serving_cell_rsrp_mw = dbm_to_mw(serving_cell['rsrp_dBm'])

    interference_mw = 0
    for signal in received_signals: 
        if signal['id'] != serving_cell['id']:
            interference_mw +=          dbm_to_mw(signal['rsrp_dBm'])
        
    noise_mw = dbm_to_mw(NOISE_FLOOR_DBM)
    sinr_linear = serving_cell_rsrp_mw / (interference_mw + noise_mw) 
    sinr_dB = mw_to_dbm(sinr_linear) 

    # Calculate RSRP 
    N = 12 # 12 Resource Blocks 

    rssi_mw = serving_cell_rsrp_mw + interference_mw
    rsrq_linear = N * (serving_cell_rsrp_mw / rssi_mw)
    rsrq_dB = mw_to_dbm(rsrq_linear)

    # Add random noise 
    rsrp_final = serving_cell['rsrp_dBm'] + random.uniform(-1.5, 1.5)
    sinr_final = sinr_dB + random.uniform(-2, 2) 
    rsrq_final = rsrq_dB + random.uniform(-1, 1)

    drive_test_results.append({
        'Latitude': point_lat, 
        'Longitude': point_lon,
        'Serving_Cell_ID': serving_cell['id'],
        'RSRP (dBm)': round(rsrp_final, 2),
        'SINR (dB)': round(sinr_final, 2),
        'RSRQ (dB)': round(rsrq_final, 2)
        })
    print("Completed!")

df = pd.DataFrame(drive_test_results)
file_path = 'hcmc_4G_simulated_data.csv' 
df.to_csv(file_path, index = False)

print(df.head())
    
