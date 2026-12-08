"""Compare Divvy's standard classic-bike fares in integer cents."""

import argparse


ANNUAL_FEE = 14_390
UNLOCK_FEE = 100
PER_MINUTE = 20
INCLUDED_MINUTES = 45


def break_even_rides(billed_minutes):
    """Return the first annual ride count where membership costs no more."""
    if billed_minutes < 1:
        raise ValueError("Billed minutes must be at least 1")
    single_ride = UNLOCK_FEE + PER_MINUTE * billed_minutes
    member_ride = PER_MINUTE * max(0, billed_minutes - INCLUDED_MINUTES)
    savings = single_ride - member_ride
    return (ANNUAL_FEE + savings - 1) // savings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("minutes", type=int, nargs="+", help="Billed minutes per ride")
    args = parser.parse_args()
    if min(args.minutes) < 1:
        parser.error("Billed minutes must be at least 1")
    print("Billed minutes | Annual rides to break even")
    for minutes in args.minutes:
        print(f"{minutes:>14} | {break_even_rides(minutes)}")


if __name__ == "__main__":
    main()
