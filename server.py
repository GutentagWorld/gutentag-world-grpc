#!/usr/bin/env python3
"""gRPC server that returns 'Gutentag, World!'.

Generate stubs first:
  python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. gutentag.proto

Run: python3 server.py
"""
import grpc
from concurrent import futures
import gutentag_pb2
import gutentag_pb2_grpc


class GutentagServicer(gutentag_pb2_grpc.GutentagServiceServicer):
    def Greet(self, request, context):
        return gutentag_pb2.GreetResponse(message='Gutentag, World!')


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    gutentag_pb2_grpc.add_GutentagServiceServicer_to_server(GutentagServicer(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print('gRPC server running on port 50051')
    server.wait_for_termination()


if __name__ == '__main__':
    serve()
