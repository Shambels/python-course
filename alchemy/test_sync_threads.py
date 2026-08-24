import asyncio


async def async_long_process():
    print("long_process_start")

    for i in range(5):
        print(f"long process: {i}")
        await asyncio.sleep(0)

    print("long_process_end")


async def other_task():
    for i in range(5):
        print(f"other task: {i}")
        await asyncio.sleep(0)


async def main():
    task1 = asyncio.create_task(async_long_process())
    task2 = asyncio.create_task(other_task())

    await task1
    await task2


asyncio.run(main())