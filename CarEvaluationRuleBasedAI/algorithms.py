# Algorithm 1: IF-THEN Rule-Based System
def if_then_rules(row):
    buying = row["buying"]
    maint = row["maint"]
    doors = row["doors"]
    persons = row["persons"]
    boot = row["lug_boot"]
    safety = row["safety"]

    # Rule 1: Reject unsafe cars and cars with a passenger capacity of two.
    if safety == "low" or persons == "2":
        return "unacc"

    # Rule 2: Reject cars with expensive buying and maintenance costs.
    if buying in ("vhigh", "high") and maint in ("vhigh", "high"):
        return "unacc"

    # Rule 3: Reject cars with medium safety and a small luggage boot.
    if safety == "med" and boot == "small":
        return "unacc"

    affordable = buying in ("med", "low") and maint in ("med", "low")

    # Rule 4: Assign very good to affordable, safe and practical cars.
    if (affordable and safety == "high"
            and doors in ("4", "5more")
            and boot in ("med", "big")):
        return "vgood"

    # Rule 5: Assign good to other affordable cars with enough luggage space.
    if affordable and boot in ("med", "big"):
        return "good"

    # Rule 6: Accept the remaining cars.
    return "acc"


# Algorithm 2: Weighted Scoring Rule-Based System
def weighted_rules(row):

    # Mandatory rejection rules.
    if row["safety"] == "low" or row["persons"] == "2":
        return "unacc"

    # Define points for each attribute.
    cost = {"vhigh": 0, "high": 6, "med": 13, "low": 20}
    doors = {"2": 0, "3": 4, "4": 8, "5more": 10}
    persons = {"2": 0, "4": 10, "more": 15}
    boot = {"small": 0, "med": 5, "big": 10}
    safety = {"low": 0, "med": 12, "high": 25}

    # Calculate the total score.
    score = (
        cost[row["buying"]]
        + cost[row["maint"]]
        + doors[row["doors"]]
        + persons[row["persons"]]
        + boot[row["lug_boot"]]
        + safety[row["safety"]]
    )

    # Apply classification rules.
    if score < 50:
        return "unacc"

    elif score < 70:
        return "acc"

    elif score < 85:
        return "good"

    elif row["safety"] == "high":
        return "vgood"

    else:
        return "good"
