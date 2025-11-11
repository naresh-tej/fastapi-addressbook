import math

def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    # Haversine formula
    rlat1, rlon1, rlat2, rlon2 = map(math.radians, (lat1, lon1, lat2, lon2))
    dlat = rlat2 - rlat1
    dlon = rlon2 - rlon1
    a = math.sin(dlat/2)**2 + math.cos(rlat1) * math.cos(rlat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(min(1, math.sqrt(a)))
    R = 6371.0088
    return R * c

