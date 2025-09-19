# Claude ComfyUI Bridge

A **Claude Desktop-optimized** MCP server that enables seamless integration between Claude AI and ComfyUI for direct image generation control.

## 🌟 Why Claude ComfyUI Bridge?

Unlike other ComfyUI MCP servers that require complex WebSocket setups or external workflow files, this bridge is designed specifically for **effortless Claude Desktop integration**.

### ✨ **Unique Features**

- **🔌 Plug & Play**: Works instantly with Claude Desktop - no complex configuration
- **🧠 Intelligent Model Selection**: Automatically detects and recommends optimal models  
- **⚙️ Complete Parameter Control**: CFG, samplers, schedulers, resolution, steps - everything
- **📊 Real-time Monitoring**: System stats, queue management, generation progress
- **🎯 Claude-Optimized**: Uses standard MCP protocol (stdio) for perfect Claude compatibility
- **🚀 One-Click Setup**: Windows installer handles everything automatically

### 🆚 **vs Other Solutions**

| Feature | Claude ComfyUI Bridge | Others |
|---------|----------------------|--------|
| Claude Desktop Ready | ✅ Instant | ❌ Complex setup |
| Protocol | ✅ Standard MCP | ❌ Custom WebSocket |
| Workflow Files | ✅ Auto-generated | ❌ Manual JSON required |
| Parameter Control | ✅ Complete (10+ params) | ❌ Limited (3-4 params) |
| Model Detection | ✅ Automatic | ❌ Manual config |
| Installation | ✅ One-click installer | ❌ Multiple manual steps |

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
3. Ask Claude: **"Generate an anime character with AOM3 model"**

## 🎨 Usage Examples

Claude can now:

```
"Show me all available models in ComfyUI"
"Generate a realistic portrait using realisticVision model"  
"Create a 768x512 image with DPM++ 2M Karras sampler, CFG 9"
"Check ComfyUI system status and GPU memory"
"Generate 3 variations of the same prompt with different seeds"
```

## 🔧 Supported Models

Works with **any ComfyUI-compatible model**:

- **🎭 Animation**: AOM3, Counterfeit, Anything v5  
- **📸 Realistic**: Realistic Vision, ChilloutMix
- **🎨 Artistic**: DreamShaper, Pony Diffusion XL
- **🌟 Custom**: Your own trained models

## 📝 API Reference

### Tools Available to Claude

- `get_system_stats()` - ComfyUI system information & GPU status
- `get_models()` - Available checkpoint models
- `generate_image()` - Full-featured image generation

### Generation Parameters

```python
# All parameters Claude can control:
prompt="beautiful anime girl"           # Required
negative_prompt="lowres, bad anatomy"   # Quality control  
model="AOM3_orangemixs.safetensors"    # Model selection
width=768, height=512                   # Resolution
steps=25                                # Sampling steps
cfg=8.5                                 # Guidance strength
sampler="euler_a"                       # Sampling algorithm
scheduler="karras"                      # Noise schedule  
seed=42                                 # Reproducibility
```

## 🏗️ Architecture

### Why This Design?

- **Standard MCP Protocol**: Uses stdio for maximum Claude compatibility
- **Dynamic Workflow Generation**: Creates ComfyUI workflows on-the-fly
- **Intelligent Defaults**: Automatically selects optimal settings
- **Error Recovery**: Graceful handling of model/parameter mismatches

### Project Structure

```
claude-comfyui-bridge/
├── mcp-server.py           # Main MCP server (Claude Desktop ready)
├── setup.bat              # Windows one-click installer  
├── requirements.txt       # Python dependencies
├── README.md              # This file
└── examples/
    ├── claude_config.json     # Claude Desktop config template
    └── usage_examples.md      # Claude interaction examples
```

## 🐛 Troubleshooting

### Common Issues

**Connection Failed**:
- ✅ Ensure ComfyUI is running on port 8188  
- ✅ Check Python is in system PATH
- ✅ Verify Claude Desktop config syntax

**Model Not Found**:
- ✅ Check model filename matches exactly (case-sensitive)
- ✅ Ensure model is in `ComfyUI/models/checkpoints/`

**Permission Errors**:
- ✅ Run setup.bat as Administrator
- ✅ Check antivirus isn't blocking Python

### Debug Mode

Enable verbose logging:
```bash
set COMFYUI_DEBUG=1
python mcp-server.py
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/awesome-feature`)
3. Commit changes (`git commit -m 'Add awesome feature'`)  
4. Push to branch (`git push origin feature/awesome-feature`)
5. Open a Pull Request

### Development Setup

```bash
git clone https://github.com/xee3d/claude-comfyui-bridge.git
cd claude-comfyui-bridge
pip install -r requirements.txt
python mcp-server.py  # Test server
```

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [ComfyUI](https://github.com/comfyanonymous/ComfyUI) - Revolutionary Stable Diffusion interface
- [Model Context Protocol](https://modelcontextprotocol.io/) - Anthropic's AI integration standard  
- [Claude AI](https://claude.ai/) - The AI assistant that can now create art

## 🔗 Links

- [ComfyUI Documentation](https://docs.comfy.org/)
- [MCP Specification](https://modelcontextprotocol.io/docs) 
- [Issue Tracker](https://github.com/xee3d/claude-comfyui-bridge/issues)
- [Discussions](https://github.com/xee3d/claude-comfyui-bridge/discussions)

---

**🎨 Bringing AI art generation directly to Claude - no web interface needed!**

*Made with ❤️ for the Claude + ComfyUI community*
