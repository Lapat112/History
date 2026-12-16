import os
from contextlib import asynccontextmanager
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from psycopg_pool import ConnectionPool
from psycopg.rows import dict_row
from fastapi import Request
from fastapi import HTTPException
from fastapi import Body                      # [แก้] เพิ่ม import ที่ขาด
from fastapi.responses import JSONResponse    # [แก้] เพิ่ม import ที่ขาด

load_dotenv()
receivedData = None

conninfo = (
    f"host={os.getenv('DB_HOST')} "
    f"port={os.getenv('DB_PORT')} "
    f"dbname={os.getenv('DB_NAME')} "
    f"user={os.getenv('DB_USER')} "
    f"password={os.getenv('DB_PASSWORD')}"
)

pool = ConnectionPool(conninfo, open=False)


@asynccontextmanager
async def lifespan(app: FastAPI):
    pool.open()
    yield
    pool.close()


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


class User(BaseModel):
    name: str


@app.get("/")
def home():
    return {"message": "this API is running 9502"}


@app.get("/History/users")
def History_users(request: Request):

    try:
        userId = request.query_params.get("Id")

        if userId:
            print("get Id")
        else:
            raise HTTPException(
                status_code=400,
                detail="Dont get id"
            )

        with pool.connection() as conn:
            with conn.cursor(row_factory=dict_row) as cur:
                cur.execute(
                    'SELECT * FROM public."SearchforPersonnel" WHERE "Usercreate" = %s',
                    (userId,)
                )

                result = cur.fetchall()

        return result

    except HTTPException:
        raise

    except Exception as error:
        print(error)

        raise HTTPException(
            status_code=500,
            detail="ดึงข้อมูลไม่สำเร็จ"
        )


@app.delete("/History/Delete/{item_id}")
async def delete_history(item_id: int):
    try:
        with pool.connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    WITH deleted_head AS (
                        DELETE FROM public."SearchforPersonnel"
                        WHERE "Id" = %s
                        RETURNING "Cvlink"
                    )
                    DELETE FROM public."CV"
                    WHERE "Id" IN (
                        SELECT "Cvlink" FROM deleted_head
                    )
                    """,
                    (item_id,)
                )

        return {
            "message": "Delete success"
        }

    except Exception as error:
        print(error)

        raise HTTPException(
            status_code=500,
            detail="Delete failed"
        )


# fix zone
# [แก้] เปลี่ยนเป็น def (sync) และใช้ psycopg แทน pool.fetchrow/execute ที่เป็นของ asyncpg
@app.put("/fix/putrun/{id}")
def update_run(id: int, body: dict = Body(...)):
    print("PUT id :", id)
    print("PUT body :", body)

    # [แก้] Gateway ส่งผล validation มา ค่าจริงอยู่ใน RawData
    data = body.get("RawData") or body

    try:
        with pool.connection() as conn:
            with conn.cursor(row_factory=dict_row) as cur:

                # [แก้] ใช้ %s แทน $1.. และ address ลงคอลัมน์ jobLocation ตามชื่อที่ front ใช้
                cur.execute(
                    'UPDATE public."SearchforPersonnel" '
                    'SET "jobName" = %s, "jobLocation" = %s, "jobType" = %s, "salary" = %s, "jobSkill" = %s '
                    'WHERE "Id" = %s RETURNING "Cvlink"',
                    (
                        data.get("jobName"), data.get("address"), data.get("jobType"),
                        data.get("salary"), data.get("jobSkill"), id,
                    ),
                )
                head_row = cur.fetchone()

                if head_row is None:
                    return JSONResponse(status_code=404, content={"message": "ไม่พบ Head ที่ id นี้", "id": id})

                cv_id = head_row["Cvlink"]
                print("CV Id :", cv_id)

                if cv_id is None:
                    return JSONResponse(status_code=400, content={"message": "Head นี้ไม่มี Cvlink", "id": id})

                cur.execute(
                    'UPDATE public."CV" '
                    'SET "FullName" = %s, "Profes" = %s, "Email" = %s, "address" = %s, "Phon" = %s, "Bio" = %s '
                    'WHERE "Id" = %s',
                    (
                        data.get("FullName"), data.get("Profes"), data.get("Email"),
                        data.get("address"), data.get("Phon"), data.get("Bio"), cv_id,
                    ),
                )

                # [แก้] ใช้ rowcount แทนเทียบสตริง "UPDATE 0"
                if cur.rowcount == 0:
                    return JSONResponse(status_code=404, content={"message": "ไม่พบ CV ที่ Cvlink นี้", "cvId": cv_id})

        return {"message": "แก้ไขข้อมูลสำเร็จ", "CvId": cv_id}

    except Exception as error:
        print("ERROR :", error)
        return JSONResponse(
            status_code=500,
            content={"message": "แก้ไขข้อมูลไม่สำเร็จ", "detail": str(error)},
        )


if __name__ == "__main__":
   uvicorn.run(app, host="localhost", port=9502)