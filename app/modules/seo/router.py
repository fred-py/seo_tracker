from fastapi import APIRouter, HTTPException
from .queries import fetch_ranked_and_unranked_data, \
  get_service_location_check_dates, get_services_locations_value, \
  get_latest_organic_search_date, fetch_top_10_rank, get_domains
from .models import SearchItemsUrl, LocationService


router = APIRouter()


@router.post('/fetch_all/', tags=['fetch_all'])
async def get_ranking_data(search_param: SearchItemsUrl):
    """
    Retrieves 3 sets of data;
    ranked, unranked and dropped keywords.
    All the above data is contained within the
    response variable.

    Test router with the following: 

    {
      "location": "Margaret River, Western Australia, Australia",
      "service": "carpet",
      "url": "https://unitedpropertyservices.au/"
    }

    """
    try:
        response = await fetch_ranked_and_unranked_data(
              search_param.location,
              search_param.service,
              search_param.url
        )
        return response
    except Exception as e:
        return {'error': str(e), 'status': 500}


@router.post('/get/top-10/rank', tags=['/get/top-10/rank'])
async def get_top_10_rank(search_param: LocationService):
    """
    Test router with the following:

    {
      "location": "Margaret River, Western Australia, Australia",
      "service": "carpet"
    }
    """
    try:
        response = await fetch_top_10_rank(
            search_param.location,
            search_param.service,
        )
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get('/services/location/', tags=['services-location'])
async def fetch_services_locations():
    response = await get_services_locations_value()
    return response


@router.post('/services/location/domains', tags=['/services/location/domains'])
async def fetch_domains(search_param: LocationService):
    """
    Returns top 10 ranking domains based on
    selected location+service combo

    {
      "location": "Margaret River, Western Australia, Australia",
      "service": "carpet"
    }
    """
    try:
        response = await get_domains(
            search_param.location,
            search_param.service,
        )
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post('/get/latest/search/date', tags=['latest-search-date'])
async def fetch_organic_ranking():
    try:
        response = await get_latest_organic_search_date()
        return response
    except Exception as e:
        return {'error': str(e), 'status': 500}


@router.post('/get-dates', tags=['get_dates'])
async def get_checked_dates(check_date_param: LocationService):
    """
    This router is used to check when the latest ranking
    data was saved to the database.

    Returns service and location ranking check dates

    Arg: location and service as strings
    Output: list of dictionaries

    Testing on browser:
    {
      "location": "Margaret River, Western Australia, Australia",
      "service": "carpet"
    }
    """
    try:
        response = await get_service_location_check_dates(
              check_date_param.location,
              check_date_param.service,
        )
        return response
    except Exception as e:
        return {'error': str(e), 'status': 500}
