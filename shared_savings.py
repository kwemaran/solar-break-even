"""Illustrative monthly settlement with flat energy rates and no minimum fee."""


def settle(onsite_kwh, exported_kwh, avoided_rate, export_rate, extra_charges, share):
    if min(onsite_kwh, exported_kwh, avoided_rate, export_rate, extra_charges) < 0:
        raise ValueError("Enter nonnegative energy, rates and charges.")
    if not 0 <= share <= 1:
        raise ValueError("Share must be between zero and one.")
    savings = onsite_kwh * avoided_rate + exported_kwh * export_rate - extra_charges
    partner = max(0, savings) * share
    return savings, partner, savings - partner


if __name__ == "__main__":
    print("Scenario,Verified value INR,Partner INR,School INR")
    for name, used, exported in [("Sunny occupied", 4000, 1000),
                                 ("Cloudy occupied", 2400, 100),
                                 ("Sunny holiday", 1000, 4000)]:
        print(name, *settle(used, exported, 8, 2, 0, .7), sep=",")
