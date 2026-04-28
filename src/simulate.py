import numpy as np

def simulate_frequency(poisson_lam, num_years) -> np.ndarray:
    """
        Simulate annual claim frequency using a Poisson distribution.

        Args:
            poisson_lam (float) : Expected number of claims per year.
            num_years (int)     : Number of years to simulate.

        Returns:
            np.ndarray: Simulated claim counts per year.
        """
    return np.atleast_1d(np.random.poisson(poisson_lam, num_years))

def simulate_lognormal(lognormal_mu, lognormal_sd, count) -> np.ndarray:
    """
        Simulate claim severity using a Lognormal distribution.

        Args:
            lognormal_mu (float) : Mean of the underlying normal distribution.
            lognormal_sd (float) : Standard deviation of the underlying normal distribution.
            count (int)          : Number of samples.

        Returns:
            np.ndarray: Simulated lognormal values.
        """
    return np.atleast_1d(np.random.lognormal(lognormal_mu, lognormal_sd, count))

def calculate_lognormal_params(average, coefficient_of_variation) -> tuple[float, float]:
    """
    Calculates lognormal mu and standard deviation from mean and coefficient of variation.
    Args:
        average (float)                  : Average.
        coefficient_of_variation (float) : Coefficient of variation.
    Returns:
        tuple:
            lognormal_mu (float) : Mean of the underlying normal distribution.
            lognormal_sd (float) : Standard deviation of the underlying normal distribution.
    """
    var = np.log(1+coefficient_of_variation**2)
    lognormal_sd = np.sqrt(var)
    lognormal_mu = np.log(average) - var / 2
    return float(lognormal_mu), float(lognormal_sd)

def simulate_claims(
    frequency_lam,
    avg_severity,
    severity_cv,
    avg_policy_limit,
    policy_limit_cv,
    num_years=1
) -> tuple[list[list[float]],list[list[float]],np.ndarray]:
    """
        Simulate individual and annual aggregate claim amounts for n years using a Poisson distribution for claim
        frequencies and a Lognormal distribution for claim severities and policy limits.

        Args:
            frequency_lam (float)    : Expected number of claims per year (Poisson mean).
            avg_severity (float)     : Average severity per individual claim.
            severity_cv (float)      : Coefficient of variation of individual claim severity.
            avg_policy_limit (float) : Average policy limit per individual claim.
            policy_limit_cv (float)  : Coefficient of variation of individual policy limits.
            num_years (int)          : Number of years to simulate. Default is 1.

        Returns:
            tuple:
                individual_claims (list[list[float]]) : Nested list where each element contains individual claim severities for a year.
                policy_limits (list[list[float]])     : Nested list where each element contains policy limits for a year.
                annual_claims (np.ndarray)            : Aggregate annual losses by year.
        """
    claim_count = simulate_frequency(frequency_lam, num_years)

    sev_mu, sev_sd = calculate_lognormal_params(avg_severity, severity_cv)
    pl_mu, pl_sd = calculate_lognormal_params(avg_policy_limit, policy_limit_cv)

    annual_claims = np.zeros(num_years)
    individual_claims = []
    policy_limits = []

    for i, count in enumerate(claim_count):
        claim_severity = simulate_lognormal(sev_mu, sev_sd, count)
        policy_limit = simulate_lognormal(pl_mu, pl_sd, count)
        annual_claims[i] = np.sum(claim_severity)
        individual_claims.append(claim_severity)
        policy_limits.append(policy_limit)

    return individual_claims, policy_limits, annual_claims

def simulate_cat_claims(
        event_frequency_lam,
        avg_event_severity,
        event_severity_cv,
        claim_count_base,
        avg_claim_severity,
        claim_severity_cv,
        num_years=1
) -> tuple[list[list[float]], np.ndarray]:
    """
    Simulate catastrophe losses by year.

    Args:
        event_frequency_lam (float) : Expected number of catastrophe events per year.
        avg_event_severity (float)  : Average event intensity factor.
        event_severity_cv (float)   : CV of event intensity.
        claim_count_base (float)    : Base expected number of claims per event.
        avg_claim_severity (float)  : Average severity per claim.
        claim_severity_cv (float)   : CV of claim severity.
        num_years (int)             : Number of simulation years.

    Returns:
        tuple:
            annual_event_losses (list[list[float]]) : Event losses per year.
            annual_cat_losses (np.ndarray)          : Aggregate catastrophe losses by year.
    """

    event_mu, event_sd = calculate_lognormal_params(avg_event_severity, event_severity_cv)
    claim_mu, claim_sd = calculate_lognormal_params(avg_claim_severity, claim_severity_cv)

    annual_event_losses = []
    annual_cat_losses = np.zeros(num_years)

    for i in range(num_years):

        year_event_losses = []

        # Number of catastrophe events in the year
        num_events = simulate_frequency(event_frequency_lam, 1)[0]

        for _ in range(num_events):

            # Event intensity factor
            event_size = simulate_lognormal(event_mu, event_sd, 1)[0]

            # Number of claims caused by this event
            mean_claims = claim_count_base * event_size
            num_claims = simulate_frequency(mean_claims, 1)[0]

            # Claim severities scaled by event intensity
            claims = simulate_lognormal(claim_mu, claim_sd, num_claims) * event_size

            # Event total loss
            event_loss = np.sum(claims)

            year_event_losses.append(event_loss)

        annual_event_losses.append(year_event_losses)
        annual_cat_losses[i] = np.sum(year_event_losses)

    return annual_event_losses, annual_cat_losses