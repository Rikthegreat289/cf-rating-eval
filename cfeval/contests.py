from cfeval.api import get

def kind(name):
    for tag in ["Div. 1 + Div. 2", "Div. 1", "Div. 2", "Div. 3", "Div. 4", "Educational", "Global"]:
        if tag in name:
            return tag
    return "other"

def fetch_rated(contests):
    rated = []
    for c in contests:
        try:
            ch = get("contest.ratingChanges", contestId=c["id"])
        except RuntimeError as e:
            print(c["id"], "skipped:", e)
            continue
        if ch:
            rated.append(c["id"])
    return rated