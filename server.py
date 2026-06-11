import socket
import asyncio
SERVER_HOST = '0.0.0.0'
SERVER_PORT = 8000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((SERVER_HOST, SERVER_PORT))
server_socket.listen(1)

print(f"Listening on Port: {SERVER_PORT}")


async def handle_request(client_socket):
    request = await asyncio.get_event_loop().sock_recv(
        client_socket,
        1024
    )

    print(request)
    headers = str(request).split('\n')

    user_name = headers[0].split()[1][1:]

    print(user_name)


    response = "HTTP/1.0 200 OK\n\Hi " + user_name

    await asyncio.get_event_loop().sock_sendall(
        client_socket,
        response.encode()
    )

    client_socket.close()

async def run_server():
    loop = asyncio.get_event_loop()

    try:
        while True:
            client_socket, address = await loop.sock_accept(server_socket)

            asyncio.create_task(
                handle_request(client_socket)
            )
    
    except KeyboardInterrupt:
        print("Closing Server...")
    
    finally:
        server_socket.close()
        print("Server Closed")

if __name__ == "__main__":
    asyncio.run(run_server())
