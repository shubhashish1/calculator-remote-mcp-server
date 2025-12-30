from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Simple calculator server")

@mcp.tool
def add(a: int, b: int) -> int:
    """This method is used to add 2 numners
        Args:
           a: first number
           b: second number
           return: sum of a and b"""
    return a + b

# Tool: Generate a random number

@mcp.tool
def random_number(min_val:int=1, max_val:int=100) -> int:
    """Generate a random number within a range
    
       Args:
         min_val: minimum value=1
         max_val: maximum value=100
         return: a random number between min_val and max_val"""
    return random.randint(min_val, max_val)

# Resource: server information

@mcp.resource("info://server")
def server_info() -> str:
    """Get information about this server"""
    info={
        "name": "simple calculator server",
        "version": "1.0.0",
        "description": "A basic mcp server with math tools",
        "tools": ["add", "random_numbers"],
        "author": "Shubhashish"
    }
    return json.dumps(info, indent=2)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=5001)
# In case of the local mcp server we were using trasport as STDIO which is default transport. Hence we kept
# it with no args
# Here we are using remote server, hence HTTP transport is used and for that we need to specifiy the transport
# Also we are providing the info that this can run in any ip. Hence put as 0.0.0.0
# To run this we need to provide command as: fastmcp run main.py --transport http --host 0.0.0.0 --port 8000
# or we can use command as: uv run main.py
# To test the server in the mcp inspector we can use command as: uv run fastmcp dev main.py
# Once the mcp inspector opens in ui we have to select the Trasnport type as Streamable HTTP  and then will click
# on connect.
# We have to now deploy this server which we can do in the fastmcp cloud with url fastmcp.cloud.
