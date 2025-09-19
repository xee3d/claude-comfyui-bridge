#!/usr/bin/env python3
"""
Standard MCP Server for ComfyUI
Based on official MCP specification
"""
import json
import sys
import asyncio
import aiohttp
import os
from typing import Dict, Any, Optional

class ComfyUIServer:
    def __init__(self):
        self.host = os.environ.get("COMFYUI_HOST", "127.0.0.1")
        self.port = int(os.environ.get("COMFYUI_PORT", "8188"))
        self.base_url = f"http://{self.host}:{self.port}"

    async def get_system_stats(self):
        try:
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=5)) as session:
                async with session.get(f"{self.base_url}/system_stats") as response:
                    if response.status == 200:
                        return await response.json()
                    return {"error": f"HTTP {response.status}"}
        except Exception as e:
            return {"error": f"Connection failed: {str(e)}"}

    async def get_models(self):
        try:
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=5)) as session:
                async with session.get(f"{self.base_url}/object_info") as response:
                    if response.status == 200:
                        data = await response.json()
                        models = {}
                        if "CheckpointLoaderSimple" in data:
                            checkpoints = data["CheckpointLoaderSimple"]["input"]["required"]["ckpt_name"][0]
                            models["checkpoints"] = checkpoints
                        return models
                    return {"error": f"HTTP {response.status}"}
        except Exception as e:
            return {"error": f"Failed to get models: {str(e)}"}

def send_response(response: Dict[str, Any]):
    """Send JSON-RPC response to stdout"""
    print(json.dumps(response, separators=(',', ':')), flush=True)

def read_request() -> Optional[Dict[str, Any]]:
    """Read JSON-RPC request from stdin"""
    try:
        line = sys.stdin.readline()
        if not line:
            return None
        return json.loads(line.strip())
    except (json.JSONDecodeError, EOFError):
        return None

async def handle_initialize(params: Dict[str, Any]) -> Dict[str, Any]:
    """Handle initialize request"""
    return {
        "protocolVersion": "2024-11-05",
        "serverInfo": {
            "name": "comfyui-mcp-server",
            "version": "1.0.0"
        },
        "capabilities": {
            "tools": {}
        }
    }

async def handle_tools_list() -> Dict[str, Any]:
    """Handle tools/list request"""
    return {
        "tools": [
            {
                "name": "get_system_stats",
                "description": "Get ComfyUI system statistics",
                "inputSchema": {
                    "type": "object",
                    "properties": {}
                }
            },
            {
                "name": "get_models", 
                "description": "Get available ComfyUI models",
                "inputSchema": {
                    "type": "object",
                    "properties": {}
                }
            }
        ]
    }

async def handle_tools_call(params: Dict[str, Any]) -> Dict[str, Any]:
    """Handle tools/call request"""
    name = params.get("name", "")
    comfyui = ComfyUIServer()
    
    if name == "get_system_stats":
        result = await comfyui.get_system_stats()
        return {
            "content": [
                {
                    "type": "text", 
                    "text": json.dumps(result, indent=2)
                }
            ]
        }
    elif name == "get_models":
        result = await comfyui.get_models()
        return {
            "content": [
                {
                    "type": "text",
                    "text": json.dumps(result, indent=2)
                }
            ]
        }
    else:
        raise ValueError(f"Unknown tool: {name}")

async def main():
    """Main MCP server loop"""
    initialized = False
    
    while True:
        try:
            request = read_request()
            if request is None:
                break
                
            jsonrpc = request.get("jsonrpc")
            if jsonrpc != "2.0":
                continue
                
            method = request.get("method", "")
            params = request.get("params", {})
            request_id = request.get("id")
            
            try:
                # Handle different methods
                if method == "initialize":
                    result = await handle_initialize(params)
                    initialized = True
                    
                elif method == "notifications/initialized":
                    # Acknowledge initialization complete
                    continue
                    
                elif method == "tools/list":
                    if not initialized:
                        raise ValueError("Server not initialized")
                    result = await handle_tools_list()
                    
                elif method == "tools/call":
                    if not initialized:
                        raise ValueError("Server not initialized") 
                    result = await handle_tools_call(params)
                    
                else:
                    raise ValueError(f"Unknown method: {method}")
                
                # Send successful response
                if request_id is not None:
                    send_response({
                        "jsonrpc": "2.0",
                        "id": request_id,
                        "result": result
                    })
                    
            except Exception as e:
                # Send error response
                if request_id is not None:
                    send_response({
                        "jsonrpc": "2.0", 
                        "id": request_id,
                        "error": {
                            "code": -32603,
                            "message": str(e)
                        }
                    })
                
        except KeyboardInterrupt:
            break
        except Exception:
            continue

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"Server error: {e}", file=sys.stderr)
        sys.exit(1)
