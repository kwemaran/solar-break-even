"""Present values under three mutually exclusive commercial rooftop agreements."""
from economics import screen


def compare(generation, share, retail, export, quote, grant, upkeep, years,
            discount, decay, lease, ppa, rent, enrolled, credit, subscriber_price,
            community_admin=0, connection_cost=0):
    """Return lifetime NPVs for the roof owner, occupant, developer and subscribers."""
    # Reuse the purchase model's validation and constant-real-price assumptions.
    screen(generation, share, retail, export, quote, grant, upkeep, years, discount, decay)
    if not 0 <= enrolled <= 1 or min(lease, ppa, rent, credit, subscriber_price,
                                      community_admin, connection_cost) < 0:
        raise ValueError("Check contract prices, costs and subscription fraction.")
    annuity = sum(1 / (1 + discount) ** y for y in range(1, years + 1))
    energy = sum(generation * (1 - decay) ** (y - 1) / (1 + discount) ** y
                 for y in range(1, years + 1))
    local = energy * share
    surplus = (energy - local) * export
    cost = quote - grant + upkeep * annuity
    booked = energy * enrolled
    # Unsubscribed community generation earns the entered fallback export rate.
    community_sales = booked * subscriber_price + (energy - booked) * export
    return {
        "Equipment lease": (0, local * retail + surplus - lease * annuity,
                            lease * annuity - cost, 0),
        "On-site PPA": (0, local * (retail - ppa), local * ppa + surplus - cost, 0),
        "Community solar": (rent * annuity, 0,
                            community_sales - (rent + community_admin) * annuity
                            - cost - connection_cost, booked * (credit - subscriber_price)),
    }
