from mcp.server.fastmcp import  FastMCP

server = FastMCP("calculator-tools", port=3338)

@server.tool()
def addition(a,b):
    return a+b

@server.tool()
def multiplication(a,b):
    return a*b

@server.tool()
def substraction(a,b):
    return a-b;

@server.tool()
def division(a,b):
    return a/b

if __name__ == "__main__":
    server.run(transport="streamable-http")