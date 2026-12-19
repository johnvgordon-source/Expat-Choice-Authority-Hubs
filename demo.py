"""Synthetic portfolio demonstration; not a production integration."""
def validate(items):
    paths=[x["path"] for x in items]
    known=set(paths)
    return {"duplicate_paths":len(paths)-len(known),"broken_links":[(x["path"],y) for x in items for y in x["related"] if y not in known]}
if __name__ == "__main__":
    result=validate([{"path":"/hub","related":["/report"]},{"path":"/report","related":["/hub"]}])
    assert result=={"duplicate_paths":0,"broken_links":[]}
    print(result)
