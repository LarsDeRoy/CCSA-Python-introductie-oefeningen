def maximale_blootstelling(db):
    if db<80:
        return float(-1)
    elif db<83:
        return float(8*3600)
    else:
        return float(4/(2**((db-83)//3))*3600)