from typing import Dict

# thresholds (tune for Kerala)
THRESHOLDS = {
    'rainfall_high_mm': 100,  # mm in last hour (example)
    'river_level_warning_m': 6.0,
    'river_level_danger_m': 7.0
}


def compute_risk(rec: Dict) -> Dict:
    score = 0.0
    reasons = []
    rain = rec.get('rainfall_mm', 0.0) or 0.0
    river = rec.get('river_level', 0.0) or rec.get('river_level_m', 0.0) or 0.0

    # rainfall contribution
    if rain >= THRESHOLDS['rainfall_high_mm']:
        score += 0.5
        reasons.append(f"Very heavy rainfall ({rain} mm)")
    elif rain >= THRESHOLDS['rainfall_high_mm'] * 0.6:
        score += 0.25
        reasons.append(f"Heavy rainfall ({rain} mm)")

    # river contribution
    if river >= THRESHOLDS['river_level_danger_m']:
        score += 0.4
        reasons.append(f"River level critical ({river} m)")
    elif river >= THRESHOLDS['river_level_warning_m']:
        score += 0.2
        reasons.append(f"River level high ({river} m)")

    # flood-prone map (if available) - placeholder
    if rec.get('is_flood_prone'):
        score += 0.2
        reasons.append('Area historically flood-prone')

    # normalize
    if score >= 0.7:
        risk = 'High'
    elif score >= 0.35:
        risk = 'Moderate'
    else:
        risk = 'Low'

    confidence = min(1.0, score)
    return {
        'risk': risk,
        'confidence': round(confidence, 2),
        'score': round(score, 2),
        'reasons': reasons
    }