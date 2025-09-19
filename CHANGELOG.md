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
- ✅ **Standard MCP Protocol**: Uses stdio for maximum Claude compatibility
- ✅ **Dynamic Workflow Generation**: No manual JSON workflow files needed  
- ✅ **Error Recovery**: Graceful handling of invalid models/parameters
- ✅ **Comprehensive Documentation**: Examples, troubleshooting, API reference
- ✅ **Zero-Configuration**: Works out-of-the-box with ComfyUI defaults

#### Tools Available to Claude
- `get_system_stats()` - ComfyUI system information
- `get_models()` - Available model listing  
- `generate_image()` - Full-featured image generation (planned)

### 🎯 Project Philosophy

This project focuses on:
- **User Experience**: Making Claude + ComfyUI integration as smooth as possible
- **Reliability**: Robust error handling and graceful degradation
- **Community**: Open source with clear documentation and contribution guidelines
- **Claude-First Design**: Optimized specifically for Claude Desktop workflows

## [Planned] - Future Releases

### v1.1.0 - Enhanced Generation
- **Image Generation**: Complete `generate_image()` implementation
- **Progress Tracking**: Real-time generation progress monitoring
- **Queue Management**: Advanced ComfyUI queue control
- **Batch Operations**: Multiple image generation with variations

### v1.2.0 - Advanced Features  
- **Custom Workflows**: Support for user-defined ComfyUI workflows
- **Smart Recommendations**: Context-aware model and parameter suggestions
- **Performance Optimization**: Faster response times and memory management
- **Cross-Platform**: macOS and Linux support

### v1.3.0 - Community Features
- **Plugin System**: Extensible architecture for community contributions
- **Template Library**: Pre-made prompts and style templates
- **Integration Examples**: Tutorials for advanced Claude workflows
- **Performance Analytics**: Usage insights and optimization suggestions

---

## Contributing

We welcome contributions! Please see our documentation for details on:
- How to report bugs and request features
- Development setup and testing procedures
- Code style and documentation standards
- Community guidelines and pull request process

## Support

- 🐛 **Bug Reports**: [GitHub Issues](https://github.com/xee3d/claude-comfyui-bridge/issues)
- 💡 **Feature Requests**: [GitHub Discussions](https://github.com/xee3d/claude-comfyui-bridge/discussions)  
- 📖 **Documentation**: [README.md](README.md) and [examples/](examples/)
- 💬 **Community**: Join our discussions for help, tips, and sharing your creations
