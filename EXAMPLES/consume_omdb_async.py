from asyncio import TaskGroup, run
from aiohttp import ClientSession
from omdblib import OMDBasync

async def get_rt_score(title, session, omdb):
    movie = await omdb.title_search(title, session=session)
    return movie.rotten_tomatoes_score

async def get_ratings(movie_titles, omdb_api_key):
    async with ClientSession() as session:
        omdb = OMDBasync(omdb_api_key)
        tasks = []
        async with TaskGroup() as tg:
            for title in movie_titles:
                tasks.append(tg.create_task(get_rt_score(title, session, omdb)))

        ratings = [task.result() for task in tasks]
        return ratings

if __name__ == '__main__':
    from nfrtitles import get_nfr_title_list
    movies = get_nfr_title_list()
    with open('../APIKEYS/omdb_api_key.txt') as omdb_api_in:
        api_key = omdb_api_in.read().rstrip()
    ratings = run(get_ratings(movies, api_key))
    print(f"ratings: {ratings}")
    print(f"{len(ratings) = }")
    