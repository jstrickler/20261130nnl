import time

import asyncio
from aiohttp import ClientSession, TCPConnector
import certifi
import ssl

from apod import fetch_apod_async

DATES = [f'2501{day:02d}' for day in range(1, 32)]

async def main():
    start_time = time.perf_counter()  # get time as float
    ssl_context = ssl._create_default_https_context(cafile=certifi.where())
    connector = TCPConnector(ssl=ssl_context) 

    async with ClientSession(connector=connector) as session:
        tasks = []
        async with asyncio.TaskGroup() as tg:
            for date in DATES:
                tasks.append(tg.create_task(fetch_apod_async(date, session)))

    end_time = time.perf_counter()
    elapsed = end_time - start_time  # number of seconds to download all images
    print(f"That took {elapsed:.2f} seconds")

if __name__ == "__main__":
    asyncio.run(main())
