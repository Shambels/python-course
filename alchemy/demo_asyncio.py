import requests
import asyncio



async def main():

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": 52.40,
        "longitude": 14.30,
        "hourly": ["temperature_2m", "precipitation_probability"],
        "timezone": "Europe/Berlin",
    }

    weather_request = asyncio.to_thread(requests.get, url, params=params)
    weather_request_response = await asyncio.gather(weather_request)
    print(weather_request_response[0].json())


# asyncio.run(main())
async def async_long_process():
    print("long_process_start")
    str =''
    r = 'a' * 1000
    for i in range(15000):
        str += f"{r}{i}"
    print("long_process end")


def sync_long_process():
    print("long_process_start")
    str =''
    r = 'a' * 1000
    for i in range(15000):
        str += f"{r}{i}"
    print("long_process end")

async def second_task():
    print("second_task start")
    await asyncio.sleep(0)
    print("second_task end")

# TASKS
async def main_tasks():
    task = asyncio.create_task(async_long_process())
    print("running in parallel")

    await task

# print('TASKS')
# asyncio.run(main_tasks())
# Executor loops

async def main_exec():
    loop = asyncio.get_running_loop()
    task = loop.run_in_executor(None, sync_long_process)
    print('running in parallel')
    await task


print("EXECUTOR LOOPS")
asyncio.run(main_exec())

# Threads


async def main_thread():
    task = asyncio.create_task(async_long_process())
    task2 = asyncio.create_task(second_task())
    await task
    await task2

print("THREADS")
asyncio.run(main_thread())



