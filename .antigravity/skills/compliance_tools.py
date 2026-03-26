def calculate_risk(confidence: float, is_structural: bool) -> float:
    """
    Calculates the risk of a compliance check.
    
    Args:
        confidence (float): Confidence level (0.0 to 1.0).
        is_structural (bool): Whether the issue is structural.
        
    Returns:
        float: Calculated risk (0.0 to 1.0).
    """
    if is_structural:
        return 1.0
    return 1.0 - confidence
