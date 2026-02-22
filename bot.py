from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.redis import RedisStorage
import asyncio
import logging
from config_reader import config
import redis

async def main():
    logging.basicConfig(level=logging.INFO)
    storage = RedisStorage.from_url(config.redis_url.get_secret_value())
    bot = Bot(token=config.bot_token.get_secret_value())
    dp = Dispatcher(storage=storage)
    r = redis.Redis(host='localhost', port=6379, db=0)
    try:
        info = r.info()
        print(info['redis_version'])
        response = r.ping()
        if response:
            print('подключение успешно')
        else:
            print("не удалось подключиться к redis")
    except redis.exceptions.RedisError as e:
        print(f'ошибка: {e}')

if __name__ == "__main__":
    asyncio.run(main())