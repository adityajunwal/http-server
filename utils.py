import json

def parse_request(request):
    arr = str(request, "utf-8").split("\r\n")

    # Get request type
    url_data = arr[0].split()
    request_type = url_data[0]
    endpoint = url_data[1]
    http_type = url_data[2]

    # Headers
    headers = {}
    for item in range(1, len(arr)):
        if not arr[item]:
            break
        
        try:
            key, value = get_header(arr[item])
            headers[key] = value
        except:
            pass

    # Body
    body = "\r\n".join(arr[item:])
    body = parse_body(body, headers)

    return {
        "metadata": {
            "method": request_type,
            "target": endpoint,
            "version": http_type 
        },
        "headers": headers,
        "body": body
    }

def parse_body(body, headers):
    content_type = headers.get("Content-Type")

    if not content_type:
        return body

    if content_type == 'application/json':
        return json.loads(body)
    
    return body

def get_header(header_item):
    data = header_item.split(":")

    if len(data) == 2:
        return data[0], data[1][1:]
    else:
        return data[0], ":".join(data[1:])[1:]