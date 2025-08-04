from symbol import parameters

from tests.constans import MOVIES_ENDPOINT, BASE_URL, HEADERS
from tests.custom_requester import CustomRequester


class MoviesAPI(CustomRequester):
    def __init__(self, session):
        super().__init__(session, url=BASE_URL, base_headers=HEADERS)

    def get_movies(self, page_size=10, page=1, min_price=None, max_price=None,
                   locations=None, published=None, genre_id=None, created_at=None,
                   expected_status_code=201):
        """
        Получение списка фильмов с параметрами.
        """
        # Формируем параметры запроса
        params = {}

        if page_size is not None:
            params["pageSize"] = page_size
        if page is not None:
            params["page"] = page
        if min_price is not None:
            params["minPrice"] = min_price
        if max_price is not None:
            params["maxPrice"] = max_price
        if locations is not None:
            params["locations"] = locations
        if published is not None:
            params["published"] = published
        if genre_id is not None:
            params["genreId"] = genre_id
        if created_at is not None:
            params["createdAt"] = created_at

        # Формируем endpoint с параметрами
        endpoint = MOVIES_ENDPOINT
        if params:
            param_strings = []
            for key, value in params.items():
                param_strings.append(f"{key}={value}")
            endpoint = f"{MOVIES_ENDPOINT}?{'&'.join(param_strings)}"

        return self.send_request(
            method="GET",
            endpoint=endpoint,
            expected_status=expected_status_code
        )


    def get_movie_by_id(self, movie_id, expected_status_code=200):
        
        return self.send_request(
            method="GET",
            endpoint=f"{MOVIES_ENDPOINT}/{movie_id}",
            expected_status=expected_status_code
        )
    
    def create_movie(self, movie_data, expected_status=201):
        
        return self.send_request(
            method="POST",
            endpoint=MOVIES_ENDPOINT,
            data=movie_data,
            expected_status=expected_status
        )

    def update_movie(self, movie_id, movie_data, expected_status=200):
    
        return self.send_request(
            method="PATCH",
            endpoint=f"{MOVIES_ENDPOINT}/{movie_id}",
            data=movie_data,
            expected_status=expected_status
        )

    def delete_movie(self, movie_id, expected_status=200):
    
        return self.send_request(
            method="DELETE",
            endpoint=f"{MOVIES_ENDPOINT}/{movie_id}",
            expected_status=expected_status
        )