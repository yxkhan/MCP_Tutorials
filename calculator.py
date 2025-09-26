from mcp.server.fastmcp import FastMCP #important for MCPs


mcp=FastMCP("math") #creating the object with the name math

@mcp.tool()  #decorator to register the function as a tool in the MCP (tool as MCP server)
def add(a:int,b:int)->int:
    """_summary_

    Args:
        a (int): _description_
        b (int): _description_

    Returns:
        int: _description_
    """
    return a+b


@mcp.tool()
def multiply(a:int,b:int)->int:
    """_summary_

    Args:
        a (int): _description_
        b (int): _description_

    Returns:
        int: _description_
    """
    return a*b

if __name__=="__main__":
    mcp.run(transport="stdio")