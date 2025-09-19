# Claude ComfyUI Bridge - Usage Examples

This document shows how Claude can interact with ComfyUI once the bridge is installed.

## 🎨 Basic Image Generation

### Simple Requests
```
"Generate an anime girl"
"Create a realistic portrait"
"Make a fantasy landscape"
```

### With Model Selection
```
"Use AOM3 model to generate an anime character"
"Generate a realistic photo with realisticVision model"
"Create art with dreamshaper model"
```

## ⚙️ Advanced Parameter Control

### Resolution & Quality
```
"Generate a 768x512 anime image with high quality"
"Create a 1024x1024 portrait with 30 sampling steps"
"Make a wallpaper-sized (1920x1080) landscape"
```

### Sampler & CFG Control  
```
"Use DPM++ 2M Karras sampler with CFG scale 9"
"Generate with Euler A sampler, 25 steps, CFG 7.5"
"Create image with ddim sampler and karras scheduler"
```

### Seed Control
```
"Generate with seed 12345 for reproducibility"  
"Create 3 variations using different seeds"
"Use the same seed but change the model"
```

## 🔍 System Management

### Status Checking
```
"Check ComfyUI system status"
"What's the current GPU memory usage?"
"Show me ComfyUI performance stats"
```

### Model Management
```
"List all available models"
"What anime models do I have installed?"
"Show realistic and artistic models separately"
```

## 🎯 Complete Example Requests

### Anime Generation
```
"Generate a beautiful anime girl with long flowing hair using AOM3 model. 
Use 768x512 resolution, DPM++ 2M Karras sampler, 25 steps, CFG 8. 
Negative prompt should avoid low quality and bad anatomy."
```

### Realistic Portrait
```
"Create a professional headshot of a business person using realisticVision model.
Set it to 512x768 portrait orientation, use Euler A sampler with 20 steps and CFG 7.
Make sure the lighting is professional and avoid any distortions."
```

### Artistic Landscape
```
"Generate a dreamy fantasy landscape with floating islands using dreamshaper model.
Make it 1024x512 panoramic format, use DPM++ SDE karras with 30 steps and CFG 9.
Include magical lighting and vibrant colors."
```

## 🔄 Batch Operations

### Multiple Variations
```
"Generate 5 different anime characters using the same prompt but different seeds"
"Create the same landscape with 3 different models for comparison"
"Make variations of this portrait with different CFG values (7, 8, 9)"
```

### Model Comparisons
```
"Generate the same prompt with AOM3, Counterfeit, and Anything v5 models"
"Compare realistic vs anime style for the same subject"
"Show me how different samplers affect the same image"
```

## 🛠️ Troubleshooting Requests

### When Things Go Wrong
```
"ComfyUI seems slow, check the system status"
"The last generation failed, what happened?"
"Clear the ComfyUI queue and start fresh"
```

### Model Issues
```
"I can't find my custom model, list all available models"
"This model name isn't working, show me the exact filename"
"What's the difference between these similar model names?"
```

## 💡 Pro Tips for Claude Interactions

### Be Specific
- ✅ "Generate anime girl with AOM3, 768x512, DPM++ 2M Karras"
- ❌ "Make me a picture"

### Combine Requests  
- ✅ "Check available models, then generate anime art with the best anime model"
- ❌ Multiple separate messages

### Use Context
- ✅ "Use the same settings as before but change the prompt to..."
- ❌ Repeating all parameters every time

### Leverage Claude's Intelligence
- ✅ "Generate a high-quality anime portrait with optimal settings"
- ❌ Manual parameter specification every time

## 🎨 Creative Workflows

### Character Design
```
1. "Show me available anime models"
2. "Generate a base character design with AOM3"  
3. "Create 3 variations with different hair colors"
4. "Refine the best one with higher resolution"
```

### Style Exploration
```
1. "Generate the same subject with 3 different artistic models"
2. "Compare realistic vs anime vs artistic styles"
3. "Pick the best style and create variations"
```

### Quality Optimization
```
1. "Generate initial concept with fast settings"
2. "Improve quality with more steps and higher resolution"  
3. "Fine-tune with different samplers for best results"
```

## 🚀 Advanced Features

### Custom Workflows
Once comfortable, ask Claude to:
- Automatically select optimal settings based on your request
- Batch generate with systematic parameter variations  
- Monitor and manage generation queues
- Provide detailed analysis of generation results

### Integration Ideas
- "Generate art, then help me write a story about it"
- "Create character designs for my game project"
- "Generate reference images for my illustration work"

---

**Remember**: Claude learns from your preferences! The more you use it, the better it gets at selecting optimal settings for your style.
