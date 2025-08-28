from fastapi import APIRouter, HTTPException

router = APIRouter()

# Dummy seed data
parties_data = {
    "ruling": [
        {"id": 1, "name": "BJP", "leader": "Narendra Modi", "founded": 1980},
        {"id": 2, "name": "Shiv Sena", "leader": "Eknath Shinde", "founded": 1966},
    ],
    "opposition": [
        {"id": 3, "name": "Congress", "leader": "Rahul Gandhi", "founded": 1885},
        {"id": 4, "name": "AAP", "leader": "Arvind Kejriwal", "founded": 2012},
        {"id": 5, "name": "TMC", "leader": "Mamata Banerjee", "founded": 1998},
    ],
}

# Create lookup dictionary for O(1) access
# amazonq-ignore-next-line
# amazonq-ignore-next-line
parties_lookup = {party["id"]: party for party in parties_data["ruling"] + parties_data["opposition"]}

@router.get("/", tags=["Parties"])
async def get_parties():
    """
    Returns ruling and opposition parties (dummy data).
    """
    return parties_data

@router.get("/{party_id}", tags=["Parties"])
async def get_party_by_id(party_id: int):
    """
    Returns details for a single party by ID.
    """
    # amazonq-ignore-next-line
    if party_id <= 0:
        raise HTTPException(status_code=400, detail="Party ID must be positive")
    
    if party_id not in parties_lookup:
        raise HTTPException(status_code=404, detail="Party not found")
    
    return parties_lookup[party_id]