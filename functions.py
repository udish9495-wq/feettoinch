def parse(feetInches):
    parts= feetInches.split(" ")
    feet = float(parts[0])
    inches = float(parts[0])
    return (feet, inches)

def convert(feet, inches):
    meters = feet*0.3048 + inches*0.0254
    return meters
