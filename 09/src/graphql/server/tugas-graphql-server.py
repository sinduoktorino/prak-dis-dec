import typing
import strawberry
from sqlmodel import Field, Session, SQLModel, create_engine, select

@strawberry.type
class Barang(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    kode: str
    nama: str
    tersedia: bool
    harga: float

engine = create_engine("sqlite:///inventaris.db")

def get_semua_barang():
    with Session(engine) as session:
        statement = select(Barang)
        results = session.exec(statement).all()
        return results

@strawberry.type
class Query:
    semua_barang: typing.List[Barang] = strawberry.field(resolver=get_semua_barang)

schema = strawberry.Schema(query=Query)
