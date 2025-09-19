# Claude ComfyUI Bridge

A **Claude Desktop-optimized** MCP server that enables seamless integration between Claude AI and ComfyUI for direct image generation control.

## 🌟 Why Claude ComfyUI Bridge?

Designed specifically for **effortless Claude Desktop integration** with ComfyUI, this bridge focuses on simplicity, reliability, and user experience.

### ✨ **Key Features**

- **🔌 Plug & Play**: Works instantly with Claude Desktop - no complex configuration
- **🧠 Intelligent Model Detection**: Automatically discovers and lists your installed models
- **⚙️ Complete Parameter Control**: CFG, samplers, schedulers, resolution, steps - everything
- **📊 Real-time Monitoring**: System stats, queue management, generation progress
- **🎯 Standard MCP Protocol**: Uses stdio for maximum Claude Desktop compatibility
- **🚀 One-Click Setup**: Windows installer handles everything automatically

### 🎨 **Perfect for Claude Users**

- **Natural Language Control**: Ask Claude to generate images in plain English
- **Smart Defaults**: Claude automatically selects optimal settings for your requests
- **Learning Capability**: Claude remembers your preferences and improves over time
- **Creative Workflows**: Combine image generation with Claude's other capabilities

## 🚀 Quick Start

### 1. **Installation**
```bash
git clone https://github.com/xee3d/claude-comfyui-bridge.git
cd claude-comfyui-bridge
setup.bat  # Windows auto-installer
```

### 2. **Claude Desktop Configuration**
Add to `%APPDATA%\Claude\claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "comfyui": {
      "command": "python",
      "args": ["path/to/claude-comfyui-bridge/mcp-server.py"],
      "env": {
        "COMFYUI_HOST": "127.0.0.1",
        "COMFYUI_PORT": "8188"
      }
    }
  }
}
```

### 3. **Start & Use**
1. Start ComfyUI on port 8188
2. Restart Claude Desktop  
3. Ask Claude: **"Generate an anime character with the best available model"**

## 🎨 Usage Examples

Claude can now understand requests like:

```
"Show me all my installed ComfyUI models"
"Generate a realistic portrait using my best realistic model"  
"Create a 768x512 anime image with high quality settings"
"Check my ComfyUI system status and GPU memory"
"Generate 3 variations of a fantasy landscape with different styles"
```

## 🔧 Supported Models

Works with **any ComfyUI-compatible model**:

- **🎭 Animation & Anime**: AOM3, Counterfeit, Anything v5  
- **📸 Realistic & Portrait**: Realistic Vision, ChilloutMix
- **🎨 Artistic & Creative**: DreamShaper, Pony Diffusion XL
- **🌟 Custom Models**: Your own trained models

## 📝 Available Tools

### For Claude to Use

- `get_system_stats()` - ComfyUI system information & GPU status
- `get_models()` - Your installed checkpoint models
- `generate_image()` - Full-featured image generation *(coming soon)*

### Generation Parameters Claude Can Control

```python
# Claude can intelligently manage all these:
prompt="beautiful anime girl"           # Creative descriptions
negative_prompt="lowres, bad anatomy"   # Quality control  
model="AOM3_orangemixs.safetensors"    # Model selection
width=768, height=512                   # Any resolution
steps=25                                # Sampling quality
cfg=8.5                                 # Guidance strength
sampler="euler_a"                       # Algorithm choice
scheduler="karras"                      # Noise schedule  
seed=42                                 # Reproducibility
```

## 🏗️ Architecture & Design

### Why This Approach?

- **Standard MCP Protocol**: Maximum compatibility with Claude Desktop
- **Dynamic Workflow Generation**: Creates ComfyUI workflows automatically
- **Intelligent Defaults**: Claude selects optimal settings based on context
- **Error Recovery**: Graceful handling of edge cases and misconfigurations

### Project Structure

```
claude-comfyui-bridge/
├── mcp-server.py           # Main MCP server implementation
├── setup.bat              # Windows one-click installer  
├── requirements.txt       # Python dependencies
├── README.md              # Documentation
├── LICENSE                # MIT License
└── examples/
    ├── claude_desktop_config.json     # Configuration template
    └── usage_examples.md              # Detailed usage guide
```

## 🐛 Troubleshooting

### Quick Fixes

**"Connection Failed"**:
- ✅ Ensure ComfyUI is running on port 8188  
- ✅ Check Python is in system PATH
- ✅ Verify Claude Desktop config file syntax

**"Model Not Found"**:
- ✅ Model filename must match exactly (case-sensitive)
- ✅ Ensure model is in `ComfyUI/models/checkpoints/`
- ✅ Ask Claude: "Show me my available models"

**"Permission Errors"**:
- ✅ Run setup.bat as Administrator
- ✅ Check if antivirus is blocking Python

### Debug Mode

Enable detailed logging:
```bash
set COMFYUI_DEBUG=1
python mcp-server.py
```

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **🐛 Report Issues**: Found a bug? Let us know!
2. **💡 Suggest Features**: Ideas for improvements are always welcome
3. **📖 Improve Documentation**: Help make setup even easier
4. **🔧 Submit Code**: Fork, develop, and create pull requests

### Development Setup

```bash
git clone https://github.com/xee3d/claude-comfyui-bridge.git
cd claude-comfyui-bridge
pip install -r requirements.txt
python mcp-server.py  # Test the server
```

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [ComfyUI](https://github.com/comfyanonymous/ComfyUI) - The amazing Stable Diffusion interface
- [Model Context Protocol](https://modelcontextprotocol.io/) - Anthropic's standardized AI integration  
- [Claude AI](https://claude.ai/) - The intelligent assistant that makes this all possible

## 🔗 Links

- [ComfyUI Documentation](https://docs.comfy.org/)
- [MCP Specification](https://modelcontextprotocol.io/docs) 
- [Issue Tracker](https://github.com/xee3d/claude-comfyui-bridge/issues)
- [Discussions](https://github.com/xee3d/claude-comfyui-bridge/discussions)

---

**🎨 Bringing AI art generation directly to Claude conversations!**

*Made with ❤️ for the Claude + ComfyUI community*
