# python-network_0

Bash scripts that use `curl` to send HTTP requests and inspect responses.

| File | Description |
|---|---|
| `0-body_size.sh` | Displays the size of the response body in bytes |
| `1-body.sh` | Displays the body of a GET response (only for a 200 status code) |
| `2-delete.sh` | Sends a DELETE request and displays the response body |
| `3-methods.sh` | Displays all HTTP methods the server accepts |
| `4-header.sh` | Sends a GET request with a custom header and displays the body |
| `5-post_params.sh` | Sends a POST request with `email` and `subject` and displays the body |
| `100-status_code.sh` | Displays only the status code of a response |
| `101-post_json.sh` | Sends a JSON POST request using the contents of a file |
| `102-catch_me.sh` | Makes the server respond with `You got me!` |
