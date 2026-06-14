import socket
import asyncio
SERVER_HOST = '0.0.0.0'
SERVER_PORT = 8000

from utils import parse_request

import utils.transport
import utils.session
async def handle_request(client_socket):
    loop = asyncio.get_running_loop()

    try:
        raw_request = await loop.sock_recv(client_socket, 1024)
        
        if not raw_request:
            return 
        
        with open("request.txt", "a") as request_writer:
            request_writer.write(raw_request.decode())
            request_writer.write("\n")
            
        print(f"\n{parse_request(request=raw_request)}\n")

        first_line = raw_request.decode(errors='replace').split('\n')[0]
        parts = first_line.split()

        
        file_name = parts[1][1:] 
        with open(file_name, "r") as file:
            body = file.read()

        response = (
            "HTTP/1.0 200 Ok\r\n"
            f"Content-Type: text/{file_name.split('.')[1]}\r\n"
            f"Content-Length: {len(body)}\r\n"
            "\r\n"
            f"{body}"
        )

        await loop.sock_sendall(client_socket, response.encode())
    
    except Exception as e:
        print(f"[Error] Handling request: {str(e)}")

    finally:
        client_socket.close()
        

async def run_server() -> None:
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.setblocking(False)
    server_socket.bind((SERVER_HOST, SERVER_PORT))
    server_socket.listen(socket.SOMAXCONN)

    print(f"Listening on port {SERVER_PORT}")

    loop = asyncio.get_running_loop()

    try:
        while True:
            client_socket, address = await loop.sock_accept(server_socket)
            print(f"[Connection] from {address}")
            asyncio.create_task(handle_request(client_socket))
    
    except asyncio.CancelledError:
        print("Server shutting down...")
    
    finally:
        server_socket.close()
        print("Server closed.")
    

if __name__ == "__main__":
    asyncio.run(run_server())