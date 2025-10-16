from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS "users" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "telegram_id" BIGINT NOT NULL
);
CREATE TABLE IF NOT EXISTS "aerich" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "version" VARCHAR(255) NOT NULL,
    "app" VARCHAR(100) NOT NULL,
    "content" JSON NOT NULL
);"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        """


MODELS_STATE = (
    "eJzdlVFv2jAUhf8K4qmTuokGaNjeAGkb00albp0mVVVkEmMsHDu1b7ZWFf99vk7ASaBp+z"
    "S6Nzj33PjcL77w0E1VQoV5d2Wo7n7oPHQlSan9UNNPO12SZV5FAchCOGNuHU4hCwOaxGDF"
    "JRGGWimhJtY8A66kVWUuBIoqtkYumZdyyW9zGoFiFFYuyPWNlblM6B0126/ZOlpyKpJaTp"
    "7g2U6P4D5z2oSzmYSPzosHLqJYiTyV3p/dw0rJXQOXgCqjkmoCFE8AneMEGLCcdDtUEdZb"
    "ipSVnoQuSS6gMvEzMcRKIkKbxrgZGZ7y9n0Q9Pth0Oufj4aDMByOeiPrdZH2S+GmGNgDKR"
    "7lsMw+zeY/cFBl31Px9lDYuB4CpOhyvD1goIIyTdLopaQbjU8j3wJuY74VPHR/114bdbzT"
    "y3UFOgoLEq//EJ1EexUVqMe8+6U0SJsKkYQ5Yjg3Bi5XfEw1j1eHlr+stK4/8Z6j2f//aP"
    "mDs0E4GPXPB7vbt1PaLt3Ta/3b/mpjpD140xXRh+lVWhoIbfAjXeaU3EWCSgZ4wYPhsIXZ"
    "z/Hl9PP48sS63tTXdV6WgqKGYD1IXI0XQCztrxPgWa/3DIDW9ShAV6sDtCcCLXawDvHL94"
    "v5YYiVlgbIK2kHvE54DKcdwQ3cHCfWFoo4NYZOjbkVVXgn38a/mlynXy8mjoIywLR7invA"
    "5F//vWz+AkJnRS0="
)
