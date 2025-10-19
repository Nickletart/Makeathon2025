import json

fakeData = [
    {
        "Minute" : 24,
        "Hour" : 4,
        "Month" : 2,
        "Day" : 15
    },
    {
        "Minute" : 47,
        "Hour" : 21,
        "Month" : 2,
        "Day" : 15
    },
    {
        "Minute" : 38,
        "Hour" : 15,
        "Month" : 2,
        "Day" : 15
    },
    {
        "Minute" : 10,
        "Hour" : 2,
        "Month" : 2,
        "Day" : 15
    },
    {
        "Minute" : 53,
        "Hour" : 8,
        "Month" : 2,
        "Day" : 15
    },
    {
        "Minute" : 3,
        "Hour" : 19,
        "Month" : 2,
        "Day" : 15
    },
    {
        "Minute" : 11,
        "Hour" : 14,
        "Month" : 2,
        "Day" : 15
    },
    {
        "Minute" : 22,
        "Hour" : 9,
        "Month" : 2,
        "Day" : 15
    },
    {
        "Minute" : 56,
        "Hour" : 14,
        "Month" : 2,
        "Day" : 15
    },
    {
        "Minute" : 54,
        "Hour" : 22,
        "Month" : 2,
        "Day" : 15
    },
    {
        "Minute" : 34,
        "Hour" : 16,
        "Month" : 2,
        "Day" : 15
    },
    {
        "Minute" : 56,
        "Hour" : 14,
        "Month" : 2,
        "Day" : 15
    }]

json_str = json.dumps(fakeData, indent=len(fakeData))
with open("FakeData.json", "w") as f:
    f.write(json_str)