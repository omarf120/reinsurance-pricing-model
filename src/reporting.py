import numpy as np

def print_sim_results(annual_claims, claim_params) -> None:
    """
    Prints simulation parameters and results.
    Args:
        annual_claims (np.ndarray) : Array of annually aggregated claims.
        claim_params (dict)        : Dictionary of claim parameters.
    Returns:
        None
    """
    print("-" * 52)

    print("Simulation Parameters:")
    for key, value in claim_params.items():
        print(f"{key:<16}: {value}")

    mean = np.mean(annual_claims)
    var = np.var(annual_claims)
    sd = np.std(annual_claims)
    minimum = np.min(annual_claims)
    pct_90 = np.percentile(annual_claims, 90)
    pct_99 = np.percentile(annual_claims, 99)
    maximum = np.max(annual_claims)

    print("\nResults:")
    print(f"{'Average of Claims':<20}: $ {mean:,.2f}")
    print(f"{'Variance of Claims':<20}:   {var:.2e}")
    print(f"{'Std. Dev. of Claims':<20}: $ {sd:,.2f}")
    print(f"{'Minimum of Claims':<20}: $ {minimum:,.2f}")
    print(f"{'90th %ile of Claims':<20}: $ {pct_90:,.2f}")
    print(f"{'99th %ile of Claims':<20}: $ {pct_99:,.2f}")
    print(f"{'Maximum of Claims':<20}: $ {maximum:,.2f}")

    print("-" * 52)

def print_xol_results(annual_claims, xs_ceded, xs_params, attachment, limit) -> None:
    """
    Prints excess of loss reinsurance treaty results.
    Args:
        annual_claims (np.ndarray) : Array of annually aggregated claims.
        xs_ceded (np.ndarray)      : Array of ceded loss per annum under the excess of loss treaty.
        xs_params (dict)           : Dictionary of excess of loss claim parameters.
        attachment (float)         : Attachment parameter.
        limit (float)              : Limit of claim years.
    Returns:
        None
    """
    print("Reinsurance Treaty Parameters - Excess of Loss:")

    if xs_params["attachment"] is not None:
        attach_pct = np.mean(annual_claims < attachment) * 100
        print(f"{'Attachment':<11}: $ {attachment:,.2f} (~{attach_pct:.2f} %ile of Claims)")
    else:
        attach_pct = xs_params['attachment_percentile']
        print(f"{'Attachment':<11}: $ {attachment:,.2f} ({attach_pct} %ile of Claims)")

    exhaustion = limit + attachment

    if xs_params["limit"] is not None:
        exhaust_pct = np.mean(annual_claims < exhaustion) * 100
        print(f"{'Exhaustion':<11}: $ {exhaustion:,.2f} "
              f"(~{exhaust_pct:.2f} %ile of Claims)")
        print(f"{'Limit':<11}: $ {limit:,.2f}")
    else:
        exhaust_pct = xs_params['exhaustion_percentile']
        print(f"{'Exhaustion':<11}: $ {exhaustion:,.2f} ({exhaust_pct} %ile of Claims)")
        print(f"{'Limit':<11}: $ {limit:,.2f}")

    mean = np.mean(xs_ceded)
    mean_retained = np.mean(annual_claims - xs_ceded)
    all_ceded = float(np.sum(xs_ceded))
    all_claims = float(np.sum(annual_claims))
    percent_ceded = all_ceded / all_claims * 100
    trig_prob = np.mean(xs_ceded > 0) * 100

    print("\nResults:")
    print(f"{'Average XOL Claim':<24}: $ {mean:,.2f}")
    print(f"{'Average Claims Retained':<24}: $ {mean_retained:,.2f}")
    print(f"{'Ceded':<24}:   {percent_ceded:,.2f}%")
    print(f"{'Trigger Probability':<24}:   {trig_prob:,.2f}%")

    print("-"*52)

def print_qs_results(annual_claims, qs_ceded, qs_params) -> None:
    """
    Prints quota share reinsurance treaty results.
    Args:
        annual_claims (np.ndarray) : Array of annually aggregated claims.
        qs_ceded (np.ndarray)      : Array of ceded loss per annum under the quota share treaty.
        qs_params (dict)           : Dictionary of quota share claim parameters.
    Returns:
        None
    """
    print("Reinsurance Treaty Parameters - Quota Share:")
    for key, value in qs_params.items():
        print(f"{key}: {value:.2f}")

    mean = np.mean(qs_ceded)
    mean_retained = np.mean(annual_claims - qs_ceded)
    all_ceded = float(np.sum(qs_ceded))
    all_claims = float(np.sum(annual_claims))
    percent_ceded = all_ceded / all_claims * 100

    print("\nResults:")
    print(f"{'Average QS Ceded Claim':<24}: $ {mean:,.2f}")
    print(f"{'Average Claims Retained':<24}: $ {mean_retained:,.2f}")
    print(f"{'Ceded':<24}:   {percent_ceded:,.2f}%")

    print("-" * 52)

def print_xolpr_results(individual_claims, xspr_ceded, xspr_params, attachment, limit) -> None:
    """
    Prints excess of loss per risk reinsurance treaty results.
    Args:
        individual_claims (list[list[float]]) : List of lists of floats of individual claims.
        xspr_ceded (list[list[float]])        : Ceded loss per claim under the excess of loss per risk treaty.
        xspr_params (dict)                    : Dictionary of excess of loss per risk parameters.
        attachment (float)                    : Loss level of each claim at which reinsurance coverage begins.
        limit (float)                         : Maximum amount payable by the reinsurer for each claim.
    Returns:
        None
    """
    print("Reinsurance Treaty Parameters - Excess of Loss per Risk:")

    if xspr_params["per_risk_attachment"] is not None:
        attach_pct = np.mean(np.concatenate(individual_claims) < attachment) * 100
        print(f"{'Attachment':<11}: $ {attachment:,.2f} (~{attach_pct:.2f} %ile of Claims)")
    else:
        attach_pct = xspr_params['attachment_percentile']
        print(f"{'Attachment':<11}: $ {attachment:,.2f} ({attach_pct} %ile of Claims)")

    exhaustion = limit + attachment

    if xspr_params["per_risk_limit"] is not None:
        exhaust_pct = np.mean(np.concatenate(individual_claims) < exhaustion) * 100
        print(f"{'Exhaustion':<11}: $ {exhaustion:,.2f} "
              f"(~{exhaust_pct:.2f} %ile of Claims)")
        print(f"{'Limit':<11}: $ {limit:,.2f}")
    else:
        exhaust_pct = xspr_params['exhaustion_percentile']
        print(f"{'Exhaustion':<11}: $ {exhaustion:,.2f} ({exhaust_pct} %ile of Claims)")
        print(f"{'Limit':<11}: $ {limit:,.2f}")

    flat_ceded = np.concatenate(xspr_ceded)
    flat_claims = np.concatenate(individual_claims)
    mean = np.mean(flat_ceded)
    mean_retained = np.mean(flat_claims - flat_ceded)
    all_ceded = float(np.sum(flat_ceded))
    all_claims = float(np.sum(flat_claims))
    percent_ceded = all_ceded / all_claims * 100
    trig_prob = np.mean(flat_ceded > 0) * 100

    print("\nResults:")
    print(f"{'Average XOLPR Claim':<24}: $ {mean:,.2f}")
    print(f"{'Average Claims Retained':<24}: $ {mean_retained:,.2f}")
    print(f"{'Ceded':<24}:   {percent_ceded:,.2f}%")
    print(f"{'Trigger Probability':<24}:   {trig_prob:,.2f}%")

    print("-"*52)

def print_ss_results(individual_claims, ss_ceded, ss_params) -> None:
    """
    Prints surplus share reinsurance treaty results.
    Args:
        individual_claims (list[list[float]]) : List of lists of floats of individual claims.
        ss_ceded (list[list[float]])          : Ceded loss per claim under the surplus share treaty.
        ss_params (dict)                      : Dictionary of surplus share claim parameters.
    Returns:
        None
    """
    print("Reinsurance Treaty Parameters - Surplus Share:")
    for key, value in ss_params.items():
        print(f"{key}: $ {value:,}")

    mean = np.mean(np.concatenate(ss_ceded))
    mean_retained = np.mean(np.concatenate(individual_claims) - np.concatenate(ss_ceded))
    all_ceded = float(np.sum(np.concatenate(ss_ceded)))
    all_claims = float(np.sum(np.concatenate(individual_claims)))
    percent_ceded = all_ceded / all_claims * 100
    trig_prob = np.mean(np.concatenate(ss_ceded) > 0) * 100

    print("\nResults:")
    print(f"{'Average SS Ceded Claim':<24}: $ {mean:,.2f}")
    print(f"{'Average Claims Retained':<24}: $ {mean_retained:,.2f}")
    print(f"{'Ceded':<24}:   {percent_ceded:,.2f}%")
    print(f"{'Trigger Probability':<24}:   {trig_prob:,.2f}%")

    print("-" * 52)