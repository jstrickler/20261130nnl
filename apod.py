import os
import requests
import json
import time

import asyncio
from aiohttp import ClientSession, TCPConnector
import certifi
import ssl


APOD_URL = "https://science.nasa.gov/wp-json/wp/v2/apod-basic"

def main(date):
    fetch_apod(date)

async def main_async(date):
    ssl_context = ssl._create_default_https_context(cafile=certifi.where())
    connector = TCPConnector(ssl=ssl_context) 
    async with ClientSession(connector=connector) as session:
        result = await fetch_apod_async(date, session)

    
def fetch_apod(date):
    url = f"{APOD_URL}/{date}"        
    response = requests.get(
        url,
        timeout=5,
    )
    if response.status_code == requests.codes.OK:
        data = response.json()
        process_data(data)
    else:
        raise ValueError(f"Bad date request for {date}")

    return response.status_code == requests.codes.OK


def process_data(data):
    if 'hdurl' in data:       
        image_url = data["hdurl"]            
        image_title = data['title']            
        image_filename = f"{image_title.replace(' ', '_')}.jpg"
                
        response = requests.get(image_url)
        if response.status_code == requests.codes.OK:
            image_path = os.path.join('../TEMP', image_filename)
            with open(image_path, 'wb') as image_out:
                image_out.write(response.content)

async def fetch_apod_async(date, session):
    url = f"{APOD_URL}/{date}"        
    async with session.get(url) as response:
        data = await response.read()
        status = await process_data_async(json.loads(data), session)
        return status

async def process_data_async(data, session):
    if 'hdurl' in data:       
        image_url = data["hdurl"]            
        image_title = data['title']            
        image_filename = f"{image_title.replace(' ', '_')}.jpg"
                
        response = await session.get(image_url)
        if response.status == 200:
            image_path = os.path.join('../TEMP', image_filename)
            with open(image_path, 'wb') as image_out:
                image_out.write(await response.read())

            return True

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 3:
        print("Please specify two dates in format YYMMDD, separated by one space")
        exit(1)
    start = time.perf_counter()
    main(sys.argv[1])
    elapsed = time.perf_counter() - start
    print(f"threaded = {elapsed:.2f} seconds")
    
    start = time.perf_counter()
    asyncio.run(main_async(sys.argv[2]))
    elapsed = time.perf_counter() - start
    print(f"async = {elapsed:.2f} seconds")
