Steps for local:
1. mcp = FastMCP(name = "Demo")#create mcp instance
2. Create tool using
@mcp.tool
def randomnumber()->int:
   """Gives a random number"""
   return 7
3. to run the server mcp.run()
4. test the server uv run fastmcp dev main.py 
5. to implement in claude desktop :
uv run fastmcp install claude-desktop main.py

Steps for remote:
1. to run the server mcp.run(transport)