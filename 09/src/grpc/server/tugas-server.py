import grpc
from concurrent import futures
from sqlmodel import Field, Session, SQLModel, create_engine, select

import tugas_pb2
import tugas_pb2_grpc

class Barang(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    kode: str
    nama: str
    tersedia: bool
    harga: float

engine = create_engine("sqlite:///inventaris.db")

class BarangServiceServicer(tugas_pb2_grpc.BarangServiceServicer):
    def GetBarang(self, request, context):
        with Session(engine) as session:
            statement = select(Barang).where(Barang.id == request.id)
            barang_result = session.exec(statement).first()

            if barang_result is None:
                context.set_code(grpc.StatusCode.NOT_FOUND)
                context.set_details("Data barang tidak ditemukan")
                return tugas_pb2.BarangResponse()

            return tugas_pb2.BarangResponse(
                id=barang_result.id,
                kode=barang_result.kode,
                nama=barang_result.nama,
                tersedia=barang_result.tersedia,
                harga=barang_result.harga,
            )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    tugas_pb2_grpc.add_BarangServiceServicer_to_server(BarangServiceServicer(), server)
    server.add_insecure_port('[::]:50051')
    print("gRPC Server Barang started. Listening on port 50051...")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()
