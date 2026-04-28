import numpy as np

def xol_layer_from_pct(claims, attachment_percentile, exhaustion_percentile) -> tuple[float, float]:
    """
    Calculate attachment and limit from percentiles.
    Args:
        claims (np.ndarray)           : Array of claims.
        attachment_percentile (float) : Percentile of claim amount at which reinsurance coverage begins.
        exhaustion_percentile (float) : Percentile of claim amount at which reinsurance coverage ends.
    Returns:
        tuple:
            attachment (float) : Loss level at which reinsurance coverage begins.
            limit (float)      : Maximum amount payable by the reinsurer.
    """
    attachment = np.percentile(claims, attachment_percentile)
    limit = np.percentile(claims, exhaustion_percentile) - attachment
    return attachment, limit

def excess_of_loss(annual_claims, attachment=None, limit=None, attachment_percentile=90, exhaustion_percentile=99) -> tuple[np.ndarray,float,float]:
    """
    Calculate ceded losses under an excess-of-loss treaty.
    Args:
        annual_claims (np.ndarray)    : Array of annually aggregated claims.
        attachment (float)            : Loss level at which reinsurance coverage begins. (Default: None)
        limit (float)                 : Maximum amount payable by the reinsurer. (Default: None)
        attachment_percentile (float) : Percentile of claim amount at which reinsurance coverage begins (Default: 90).
        exhaustion_percentile (float) : Percentile of claim amount at which reinsurance coverage ends (Default: 99).
    Returns:
        tuple:
            xs_ceded (np.ndarray)  : Array of ceded loss under the excess of loss treaty.
            attachment (float)     : Loss level at which reinsurance coverage begins.
            limit (float)          : Maximum amount payable by the reinsurer.
    """
    attachment_from_percentile, limit_from_percentile = xol_layer_from_pct(annual_claims, attachment_percentile, exhaustion_percentile)

    if attachment is None:
        attachment = attachment_from_percentile

    if limit is None:
        limit = limit_from_percentile

    xs_ceded = np.minimum(np.maximum(annual_claims - attachment, 0), limit)

    return xs_ceded, attachment, limit

def quota_share(annual_claims, quota_share_ratio) -> np.ndarray:
    """
    Calculate ceded losses under a quota share treaty.
    Args:
        annual_claims (np.ndarray) : Array of annually aggregated claims.
        quota_share_ratio (float)  : Ratio of quota share.
    Returns:
        np.ndarray: Array of ceded loss under the quota share treaty.
    """
    qs_ceded = annual_claims * quota_share_ratio

    return qs_ceded

def per_risk_xol(individual_claims, per_risk_attachment=None, per_risk_limit=None, attachment_percentile=90, exhaustion_percentile=99) -> tuple[list[list[float]],float,float]:
    """
    Calculate ceded losses under a per risk excess of loss treaty.
    Args:
        individual_claims (list[list[float]]) : Nested list where each element contains individual claim severities for a year.
        per_risk_attachment (float)           : Retention per individual claim. (Default: None)
        per_risk_limit (float)                : Maximum ceded per individual claim. (Default: None)
        attachment_percentile (float)         : Percentile of claim amount at which reinsurance coverage begins (Default: 90).
        exhaustion_percentile (float)         : Percentile of claim amount at which reinsurance coverage ends (Default: 99).
    Returns:
        tuple:
            xspr_ceded (list[list[float]])  : Nested list where each element contains ceded claim amounts for a year.
            per_risk_attachment (float)     : Loss level of each claim at which reinsurance coverage begins.
            per_risk_limit (float)          : Maximum amount payable by the reinsurer for each claim.
    """
    if not individual_claims:
        raise ValueError("individual_claims is empty.")

    all_claims = np.concatenate(individual_claims)

    attachment_from_percentile, limit_from_percentile = xol_layer_from_pct(all_claims, attachment_percentile,
                                                                           exhaustion_percentile)
    if per_risk_attachment is None:
        per_risk_attachment = attachment_from_percentile

    if per_risk_limit is None:
        per_risk_limit = limit_from_percentile

    xspr_ceded = [[min(max(c - per_risk_attachment, 0), per_risk_limit) for c in year] for year in individual_claims]

    return xspr_ceded, per_risk_attachment, per_risk_limit

def surplus_share(individual_claims, policy_limits, ss_retention) -> list[list[float]]:
    """
    Calculate ceded losses under a surplus share treaty.
    Args:
        individual_claims (list[list[float]]) : Nested list where each element contains individual claim severities for a year.
        policy_limits (list[list[float]])     : Nested list where each element contains policy limits for a year.
        ss_retention (float)                  : Retention per surplus share.
    Returns:
        ss_ceded (list[list[float]])  : Nested list where each element contains ceded claim amounts for a year.
    """

    ss_ceded = [
        [
            claim * max((policy_limit - ss_retention) / policy_limit, 0)
            for claim, policy_limit in zip(year_claims, year_limits)
        ]
        for year_claims, year_limits in zip(individual_claims, policy_limits)
    ]

    return ss_ceded

def cat_xol(event_losses_by_year, attachment, limit):
    """

    """
    pass
