import random, requests,urllib.parse
HEADERS = {"User-Agent": "APCSP-Animal-Game/1.0 (student project)"}


def get_scientific_name():
    maxAnimals = 5000000
    good_species = []
    offset = random.randint(0, maxAnimals)
    params = {"rank_level": 10, "taxon_id": 40151, "offset": offset}

    response = requests.get("https://api.inaturalist.org/v1/observations/species_counts", params=params)
    data = response.json()

    if "results" not in data:
         while "results" not in data:
            offset = random.randint(0, maxAnimals)
            params = {"rank_level": 10, "taxon_id": 40151, "offset": offset}
            response = requests.get("https://api.inaturalist.org/v1/observations/species_counts", params=params)
            data = response.json()

    else:
        for species in data["results"]:
            obs_count = species.get("count", 0)
            if obs_count > 50:
                taxon_info = species.get("taxon", {})
                name = taxon_info.get("name", "Unknown Taxon")
                good_species.append(name)

    return random.choice(good_species)


def get_common_name(scientific_name):

    url = "https://api.gbif.org/v1/species/search"
    r = requests.get(url, params={"q": scientific_name, "limit": 20}, timeout=15)
    r.raise_for_status()
    results = r.json().get("results", [])

    for s in results:
        if s.get("rank") == "SPECIES" and s.get("vernacularNames"):
            return s["vernacularNames"][0]

    return None
def get_summary(title: str):
    safe_title = urllib.parse.quote(title.replace(" ", "_"))
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{safe_title}"
    headers = {"User-Agent": "APCSP-Animal-Project/1.0 (student project)"}

    r = requests.get(url, headers=headers, timeout=20)
    if r.status_code != 200:
        return None

    data = r.json()
    data = data.get("extract")
    data = str(data)
    data = data.split(". ")
    return "\n".join(data)

def get_fun_fact( scientific_name: str,common_name: str):
    # Try scientific page first (often exists: Panthera leo)
    summary = get_summary(scientific_name)
    if not summary:
        summary = get_summary(common_name)
    if not summary:
        return None

    # “Fun fact”: first sentence
    return summary
sci = (get_scientific_name())
common_name = get_common_name(sci)
print(common_name)
common_name = str(common_name)
common_name = common_name.split()
common_name = common_name[1:]
print(common_name)
common_name = " ".join(common_name)
common_name = common_name[:-1]
summary = get_fun_fact(sci,common_name)
print(common_name)

common_name = common_name.split()
print(common_name)
for i in common_name:
    if summary.lower().count(i.lower()) > 0:
        summary = summary.lower().replace(i.lower(),"---")
print(summary)