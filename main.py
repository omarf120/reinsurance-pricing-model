import numpy as np
import matplotlib.pyplot as plt
import src.simulate as sim
import src.treaties as tr
import src.plotting as pl
import src.reporting as rp

if __name__ == "__main__":

    # Simulate Claims and Policy Limits

    # Set Random Seed
    np.random.seed(120)

    # Claim Parameters for Frequency, Severity, and Policy Limits
    claim_params = {
        # Frequency - Poisson Distribution
        "frequency_lam": 100, # Mean and variance of frequency per year

        # Severity - Lognormal Distribution
        "avg_severity" : 35_000, # Mean of the severity per claim
        "severity_cv"  : 1.3,    # Coefficient of variation per claim

        # Policy Limits - Lognormal Distribution
        "avg_policy_limit" : 250_000, # Mean of the policy limit per claim
        "policy_limit_cv"  : 1.8,     # Coefficient of variation of the policy limit per claim

        "num_years": 10000 # Number of years to simulate
    }

    # Run Simulation
    individual_claims, policy_limits, annual_claims = sim.simulate_claims(**claim_params)

    # Print Simulation Parameters and Results
    rp.print_sim_results(annual_claims, claim_params)

    # Reinsurance Treaty - Excess of Loss

    # Excess of Loss Parameters
    xs_params = {
        "attachment" : None, # Set manually else default attachment is 90th %ile of claims
        "limit"      : None, # Set manually else default exhaustion is 99th %ile of claims

        # Percentiles Only Apply if "attachment" or "limit" are None
        "attachment_percentile" : 90, # Default 90
        "exhaustion_percentile" : 99  # Default 99
    }

    # Calculate Ceded Amounts After Applying Excess of Loss
    xs_ceded, xs_attachment, xs_limit = tr.excess_of_loss(annual_claims, **xs_params)

    # Print Excess of Loss Reinsurance Parameters and Results
    rp.print_xol_results(annual_claims, xs_ceded, xs_params, xs_attachment, xs_limit)

    # Reinsurance Treaty - Excess of Loss per Risk

    # Excess of Loss per Risk Parameters
    xspr_params = {
        "per_risk_attachment" : None,  # Set manually else default attachment is 90th %ile of claims
        "per_risk_limit"      : None,  # Set manually else default exhaustion is 99th %ile of claims

        # Percentiles Only Apply if "attachment" or "limit" are None
        "attachment_percentile": 90, # Default 90
        "exhaustion_percentile": 99  # Default 99
    }

    # Calculate Ceded Amounts After Applying Excess of Loss per Risk
    xspr_ceded, per_risk_attachment, per_risk_limit = tr.per_risk_xol(individual_claims, **xspr_params)

    # Print Excess of Loss per Risk Results
    rp.print_xolpr_results(individual_claims, xspr_ceded, xspr_params, per_risk_attachment, per_risk_limit)
    xspr_ceded = np.concatenate(xspr_ceded)

    # Reinsurance Treaty - Quota Share

    # Quota Share Parameters
    qs_params = {
        "quota_share_ratio": 0.4 # Quota Share Ratio (proportion ceded)
    }

    # Calculate Ceded Amounts After Applying Quota Share
    qs_ceded = tr.quota_share(annual_claims, **qs_params)

    # Print Quota Share Reinsurance Parameters and Results
    rp.print_qs_results(annual_claims, qs_ceded, qs_params)

    # Reinsurance Treaty - Surplus Share

    # Surplus Share Parameters
    ss_params = {
        "ss_retention": 100_000 # amount retained by primary insurer
    }

    # Calculate Ceded Amounts After Applying Surplus Share
    ss_ceded = tr.surplus_share(individual_claims, policy_limits, **ss_params)

    # Print Surplus Share Reinsurance Parameters and Results
    rp.print_ss_results(individual_claims, ss_ceded, ss_params)
    ss_ceded = np.concatenate(ss_ceded)

    # Reinsurance Treaty - Catastrophe Excess of Loss

    # Catastrophe Excess of Loss Parameters
    # cat_params = {
    #     # Frequency - Poisson Distribution
    #     "event_frequency_lam" : 2, # Expected number of catastrophe events per year.
    #
    #     # Event Severity - Lognormal Distribution
    #     "avg_event_severity"  : 3,   # Average event intensity factor.
    #     "event_severity_cv"   : 0.8, # CV of event intensity.
    #
    #     # Claim Severity - Lognormal Distribution
    #     "claim_count_base"    : 25,    # Base expected number of claims per event.
    #     "avg_claim_severity"  : 50000, # Average severity per claim.
    #     "claim_severity_cv"   : 1.2,   # CV of claim severity.
    #
    #     "num_years"           : 10000 # Number of simulation years.
    # }

    # Plot Histograms
    fig, ax = pl.plot_hist(annual_claims, xs_ceded, xs_ceded[xs_ceded > 0], xspr_ceded, xspr_ceded[xspr_ceded>0],
                           qs_ceded, ss_ceded, ss_ceded[ss_ceded>0],
                           titles=["Claims",
                                   "XOL Ceded",
                                   "XOL Ceded Given Trigger",
                                   "XOLPR Ceded",
                                   "XOLPR Ceded Given Trigger",
                                   "Quota Share",
                                   "Surplus Share",
                                   "Surplus Share Given Trigger"], main_title="Histograms")
    plt.show()

