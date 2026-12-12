from pydantic import BaseModel


class SearchItemsUrl(BaseModel):
    location: str
    service: str
    url: str


class SearchItemsDomain(BaseModel):
    location: str
    service: str
    domain: str


class LocationService(BaseModel):
    location: str
    service: str
