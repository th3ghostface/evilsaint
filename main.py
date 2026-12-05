import asyncio

from controllers.main_contrl import MainController
from utils.terminal import clean_terminal


async def main():
    clean_terminal()

    app = MainController()
    await app.run()


if __name__ == "__main__":
    try:
        asyncio.run(main())

    except KeyboardInterrupt:
        print("\n[!] EvilSaint cerrado por el usuario.")