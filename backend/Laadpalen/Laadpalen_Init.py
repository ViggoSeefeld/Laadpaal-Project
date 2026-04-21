import requests
from typing import List

class Laadpaal:
    def __init__(self, id: int, name: str, location: str, status: str):
        self.id = id
        self.name = name
        self.location = location
        self.status = status

def fetch_laadpalen() -> List[Laadpaal]:
    """Fetch laadpaal data from localhost:5000 and create instances"""
    try:
        response = requests.get('http://localhost:5000/laadpalen')
        response.raise_for_status()
        data = response.json()
        
        laadpalen = []
        for item in data:
            laadpaal = Laadpaal(
                id=item.get('id'),
                name=item.get('name'),
                location=item.get('location'),
                status=item.get('status')
            )
            laadpalen.append(laadpaal)
        
        return laadpalen
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return []

if __name__ == "__main__":
    laadpalen = fetch_laadpalen()
    for paal in laadpalen:
        print(f"ID: {paal.id}, Name: {paal.name}, Location: {paal.location}, Status: {paal.status}")