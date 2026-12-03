import grpc
import tugas_pb2
import tugas_pb2_grpc

def run_client():
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = tugas_pb2_grpc.BarangServiceStub(channel)

        # Mengambil satu data barang dengan id = 1
        request = tugas_pb2.BarangRequest(id=1)

        try:
            response = stub.GetBarang(request)
            print(f"ID       : {response.id}")
            print(f"Kode     : {response.kode}")
            print(f"Nama     : {response.nama}")
            print(f"Tersedia : {response.tersedia}")
            print(f"Harga    : {response.harga:.2f}")
        except grpc.RpcError as e:
            print(f"Error: {e.code()} {e.details()}")

if __name__ == '__main__':
    run_client()
