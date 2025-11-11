
def purify_water():

    turbidity = 5.0
    tds = 700
    bacteria = True
    ph = 5.8


    print("Initial water quality:")
    print("Turbidity =", turbidity)
    print("TDS =", tds)
    print("Bacteria =", bacteria)
    print("pH =", ph)
    print()

    if turbidity > 1:
        print("→ Turbidity > 1 → Action Taken: Sedimentation")
        turbidity = 0.5


    if tds > 300:
        print("→ TDS > 300 → Action Taken: Reverse Osmosis")
        tds = 280


    if bacteria:
        print("→ Bacteria = True → Action Taken: UV Treatment")
        bacteria = False
    # pH should be in the range 6.5 to 8.5
    if ph < 6.5:
        print("→ pH < 6.5 → Action Taken: Add Chemicals")
        ph = 7.2  # Simulate adjustment
    elif ph > 8.5:
        print("→ pH > 8.5 → Action Taken: Add Chemicals")
        ph = 7.4  # Simulate adjustment


    print()
    print("Water quality after treatment:")
    print("Turbidity =", turbidity)
    print("TDS =", tds)
    print("Bacteria =", bacteria)
    print("pH =", ph)
    print()


    print("Goal Achieved: Water is purified and safe for drinking.")



purify_water()
