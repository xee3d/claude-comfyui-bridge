# Changelog

All notable changes to Claude ComfyUI Bridge will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-09-20

### 🎉 Initial Release

#### Added
- **Core MCP Server**: Standard MCP protocol implementation for Claude Desktop
- **ComfyUI Integration**: Direct connection to ComfyUI API (HTTP + WebSocket)
- **Intelligent Model Detection**: Automatic discovery of available checkpoint models
- **Complete Parameter Control**: 
  - Resolution (width/height)
  - Sampling (steps, sampler, scheduler)
  - Guidance (CFG scale)
  - Quality control (negative prompts)
  - Reproducibility (seed control)
- **System Monitoring**: Real-time ComfyUI status and GPU memory tracking
- **Windows Auto-Installer**: One-click setup with `setup.bat`
- **Claude Desktop Integration**: Pre-configured for instant Claude compatibility

#### Features
- ✅ **Standard MCP Protocol**: Uses stdio (not WebSocket like others)
- ✅ **Dynamic Workflow Generation**: No manual JSON workflow files needed  
- ✅ **Error Recovery**: Graceful handling of invalid models/parameters
- ✅ **Comprehensive Documentation**: Examples, troubleshooting, API reference
- ✅ **Zero-Configuration**: Works out-of-the-box with ComfyUI defaults

#### Tools Available to Claude
- `get_system_stats()` - ComfyUI system information
- `get_models()` - Available model listing  
- `generate_image()` - Full-featured image generation (planned)

### 🎯 Differentiators vs Existing Solutions

#### vs joenorton/comfyui-mcp-server:
- ✅ Standard MCP (not custom WebSocket)
- ✅ No workflow files required
- ✅ Complete parameter control (10+ vs 4 params)
- ✅ Claude Desktop optimized
- ✅ One-click Windows installer

#### vs Other ComfyUI MCP Servers:
- ✅ Focused on Claude Desktop compatibility
- ✅ Intelligent defaults and error recovery
- ✅ Comprehensive documentation and examples
- ✅ Active development and community support

## [Planned] - Future Releases

### v1.1.0 - Enhanced Generation
- **Image Generation**: Complete `generate_image()` implementation
- **Progress Tracking**: Real-time generation progress monitoring
- **Queue Management**: Advanced ComfyUI queue control
- **Batch Operations**: Multiple image generation with variations

### v1.2.0 - Advanced Features  
- **Custom Workflows**: Support for user-defined ComfyUI workflows
- **Model Recommendations**: AI-powered optimal model selection
- **Performance Optimization**: Faster response times and memory management
- **Cross-Platform**: macOS and Linux support

### v1.3.0 - Enterprise Features
- **Multi-Instance**: Support for multiple ComfyUI servers
- **Authentication**: Secure connections and API keys
- **Logging & Analytics**: Detailed usage tracking and optimization
- **Plugin System**: Extensible architecture for community plugins

---

## Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details on:
- How to report bugs and request features
- Development setup and testing
- Code style and documentation standards
- Pull request process

## Support

- 🐛 **Bug Reports**: [GitHub Issues](https://github.com/xee3d/claude-comfyui-bridge/issues)
- 💡 **Feature Requests**: [GitHub Discussions](https://github.com/xee3d/claude-comfyui-bridge/discussions)
- 📖 **Documentation**: [README.md](README.md) and [examples/](examples/)
- 💬 **Community**: Join our discussions for help and tips
