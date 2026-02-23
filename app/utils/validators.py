def validate_homogenizer(data):
    errors = []
    moisture = data.get('moisture')
    flow = data.get('flow')
    if moisture is None:
        errors.append("Homogenizer moisture content is missing")
    elif not isinstance(moisture, (int, float)) or moisture < 0 or moisture > 100:
        errors.append("Homogenizer moisture content must be between 0 and 100")
    if flow is None:
        errors.append("Homogenizer flow rate is missing")
    elif not isinstance(flow, (int, float)) or flow <= 0:
        errors.append("Homogenizer flow rate must be a positive number")
    return errors

def validate_ad(data):
    errors = []
    temp = data.get('temperature')
    time = data.get('retention_time')
    if temp is None:
        errors.append("AD temperature is missing")
    elif not isinstance(temp, (int, float)) or temp < 20 or temp > 70:
        errors.append("AD temperature must be between 20°C and 70°C")
    if time is None:
        errors.append("AD retention time is missing")
    elif not isinstance(time, (int, float)) or time < 5 or time > 60:
        errors.append("AD retention time must be between 5 and 60 days")
    return errors

def validate_htc(data):
    errors = []
    temp = data.get('temperature')
    press = data.get('pressure')
    if temp is None:
        errors.append("HTC temperature is missing")
    elif not isinstance(temp, (int, float)) or temp < 150 or temp > 300:
        errors.append("HTC temperature must be between 150°C and 300°C")
    if press is None:
        errors.append("HTC pressure is missing")
    elif not isinstance(press, (int, float)) or press < 10 or press > 50:
        errors.append("HTC pressure must be between 10 and 50 bar")
    return errors

def validate_compressor(data):
    errors = []
    ratio = data.get('pressure_ratio')
    eff = data.get('efficiency')
    if ratio is None:
        errors.append("Compressor pressure ratio is missing")
    elif not isinstance(ratio, (int, float)) or ratio < 2 or ratio > 30:
        errors.append("Compressor pressure ratio must be between 2 and 30")
    if eff is None:
        errors.append("Compressor efficiency is missing")
    elif not isinstance(eff, (int, float)) or eff < 50 or eff > 100:
        errors.append("Compressor efficiency must be between 50% and 100%")
    return errors

def validate_turbine(data):
    errors = []
    eff = data.get('efficiency')
    if eff is None:
        errors.append("Turbine efficiency is missing")
    elif not isinstance(eff, (int, float)) or eff < 50 or eff > 100:
        errors.append("Turbine efficiency must be between 50% and 100%")
    return errors

def validate_all(input_data):
    errors = []
    errors.extend(validate_homogenizer(input_data.get('homogenizer', {})))
    errors.extend(validate_ad(input_data.get('ad', {})))
    errors.extend(validate_htc(input_data.get('htc', {})))
    errors.extend(validate_compressor(input_data.get('compressor', {})))
    errors.extend(validate_turbine(input_data.get('turbine', {})))
    return errors