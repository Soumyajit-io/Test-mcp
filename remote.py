from fastmcp import FastMCP

mcp = FastMCP(name = "Demo222")#create mcp instance

@mcp.tool()
def randomnumber()->int:
   """Gives a random number"""
   return 7

@mcp.tool()
def add_num (a:int,b:int)->int:
   """
   Takes two number and add them
   :param a: first number
   :param b: Second number
   """
   return a+b

if __name__ == "__main__":
   mcp.run(transport="http", host="0.0.0.0", port=8000)