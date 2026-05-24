---
sidebar_position: 3
title: "ComfyUI"
---

:::warning 警告
本教程由社区贡献，不受 Open WebUI 团队支持。它仅作为如何针对您特定使用场景自定义 Open WebUI 的演示。想要贡献？请查看贡献教程。
:::

ComfyUI 是一个用于 Stable Diffusion 的强大且模块化的基于节点的 GUI。它赋予了用户对图像生成过程的高度控制权。了解更多信息或从其 [GitHub 页面](https://github.com/comfyanonymous/ComfyUI) 下载。

要在运行 ComfyUI 的同时使其对 Open WebUI 可用，您必须启动它时加上 `--listen` 参数以绑定到 `0.0.0.0`。这允许它接受来自您网络上其他计算机的连接。

一旦运行，ComfyUI 界面将可通过 `http://<your_comfyui_ip>:8188` 访问。

![Screenshot of the ComfyUI server startup command with the --listen flag highlighted.](/images/image-generation-and-editing/comfyui-listen-flag.png)

## 将 ComfyUI 连接到 Open WebUI {#connecting-comfyui-to-open-webui}

由于 Open WebUI 通常运行在 Docker 容器内部，您必须确保容器能够通过 `host.docker.internal` 访问宿主机上运行的 ComfyUI 应用程序。

1. **主机绑定检查：** 确保 ComfyUI 运行时使用了 `--listen 0.0.0.0` 参数（第 5 步）。
2. **防火墙检查：** 如果主机的防火墙（UFW）处于激活状态，确保允许端口 8188 的流量（`sudo ufw allow 8188/tcp`）。

3. **Docker 运行命令（Linux 原生 Docker）：**
对于未运行 Docker Desktop 的 Linux 用户，在运行 Open WebUI 容器时，您必须显式地映射宿主机网关。

```docker
docker run -d -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e COMFYUI_BASE_URL=http://host.docker.internal:8188/ \
  -e ENABLE_IMAGE_GENERATION=True \
  -v open-webui:/app/backend/data \
  --name open-webui \
  --restart always \
  ghcr.io/open-webui/open-webui:main
```

一旦您安装并运行了 ComfyUI，您就可以从管理员设置将其连接到 Open WebUI。

## 图像提示词生成 {#image-prompt-generation}

此功能使用语言模型，根据您的初始输入自动生成更详细、更具创意的提示词，从而获得更好的图像生成效果。

**Image Prompt Generation**（图像提示词生成）开关位于 **Admin Panel > Settings > Images**（管理员面板 > 设置 > 图像）的 “Image Generation”（图像生成）部分下，在选择图像生成引擎**之前**。

要自定义生成提示词时所使用的提示词模板，请前往 **Admin Panel > Settings > Interface > Tasks**（管理员面板 > 设置 > 界面 > 任务）。

![Screenshot showing the Image Prompt Generation toggle location in Images settings](/images/image-generation-and-editing/image-prompt-generation-toggle.png)

## 创建图像（图像生成） {#create-image-image-generation}

1. **导航至图像设置：** 在 Open WebUI 中，前往 **Admin Panel** > **Settings** > **Images**（管理员面板 > 设置 > 图像）。

2. **启用并配置 ComfyUI：**
    - 确保页面顶部的 **Image Generation**（图像生成）开关已启用。
    - 在 **Create Image**（创建图像）部分下，将 **Image Generation Engine**（图像生成引擎）设置为 `ComfyUI`。
    - **Model**（模型）：选择用于生成图像的基础模型。
    - **Image Size**（图像尺寸）：定义生成图像的分辨率（例如 512x512, 1024x1024）。
    - **Steps**（步数）：采样步数；较高的值可以提高图像质量，但需要更长的处理时间。
    - 在 **ComfyUI Base URL** 字段中，输入您正在运行的 ComfyUI 实例地址（例如 `http://host.docker.internal:8188/`）。
    - 点击 URL 字段旁边的**刷新图标**（🔄）以验证连接。此时应该会出现成功消息。
    - 如果您的 ComfyUI 实例需要 API 密钥，请在 **ComfyUI API Key** 字段中输入它。

    ![Screenshot of the Open WebUI Images settings page with ComfyUI selected for image generation.](/images/image-generation-and-editing/comfyui-generation-settings.png)

3. **上传您的 ComfyUI 工作流：**
    - 首先，您需要从 ComfyUI 中以正确的格式导出工作流。在 ComfyUI 界面中，点击左上角的 ComfyUI 标志并点击 **Settings**（设置）。然后搜索并开启 **"Dev Mode"**（开发模式）选项，该选项的描述为 **"Enable dev mode options (API save, etc.)"**（启用开发模式选项，如 API 保存等）。

    ![Screenshot of the ComfyUI settings with the "Dev Mode" toggle highlighted.](/images/image-generation-and-editing/comfyui-dev-mode.png)

    - 仍在 ComfyUI 中时，加载您想要使用的**图像生成**工作流，然后点击点击 ComfyUI 标志后在 **File** 子菜单中找到的 **"Export (API)"**（导出 (API)）按钮。系统会提示您为文件命名。给它起一个好记的名字并下载。

    ![Screenshot of the "Save (API Format)" button in the ComfyUI interface.](/images/image-generation-and-editing/comfyui-save-api-format.png)
    - 回到 Open WebUI，在 **ComfyUI Workflow** 部分下，点击 **Upload**（上传）。选择您刚刚下载的 JSON 工作流文件。

    ![Screenshot of the ComfyUI Workflow section in Open WebUI, showing the upload button.](/images/image-generation-and-editing/comfyui-workflow-upload.png)

4. **映射工作流节点：**
    导入工作流后，您必须将工作流中的节点 ID 映射到 Open WebUI 中对应的字段。每个参数有两个字段：

    - **Key (左侧字段)：** 工作流中的输入参数名称（例如 `text`, `ckpt_name`, `seed`）
    - **Node Ids (右侧字段)：** 包含此输入的节点 ID（多个 ID 用逗号分隔）

    UI 显示了六个用于图像生成的可配置参数：

    | 参数 | 默认键名 (Key) | 是否必填 | 描述 |
    |-----------|-------------|----------|-------------|
    | Prompt* | `text` | 是 | 正向提示词文本 |
    | Model | `ckpt_name` | 否 | Checkpoint 模型名称 |
    | Width | `width` | 否 | 输出图像宽度 |
    | Height | `height` | 否 | 输出图像高度 |
    | Steps | `steps` | 否 | 采样步数 |
    | Seed | `seed` | 否 | 用于复现的随机种子 |

    **注意：** 必填参数标有星号 (*)。只有 prompt（提示词）节点 ID 是严格必填的。

    您可以通过在 ComfyUI 中点击某个节点并查看其属性详情来找到该节点的 ID。

    ![Screenshot of the ComfyUI Workflow Nodes section in Open WebUI, showing the mapping fields.](/images/image-generation-and-editing/comfyui-node-mapping.png)

    :::info 信息
    您可能需要调整 Open WebUI 的 `ComfyUI Workflow Nodes` 部分中的某个 `Key`，以匹配您工作流中的节点。例如，根据您的工作流结构，默认的 `seed` 键可能需要更改为 `noise_seed`。
    :::

    :::tip 提示
    某些工作流（例如使用任何 Flux 模型的工作流）可能会使用多个节点 ID，这些 ID 是填入 Open WebUI 中其节点输入字段所必需的。如果节点输入字段需要多个 ID，则节点 ID 应以逗号分隔（例如 `1` 或 `1, 2`）。
    :::

5. **保存配置：**
    - 点击页面底部的 **Save**（保存）按钮以最终确定配置。您现在可以在 Open WebUI 中使用 ComfyUI 进行图像生成了。

![Screenshot of an image being generated in the chat using ComfyUI.](/images/image-generation-and-editing/comfyui-create-image-in-chat.png)

## 编辑图像 {#edit-image}

Open WebUI 还支持通过 ComfyUI 进行图像编辑，允许您修改现有的图像。

1. **导航至图像设置：** 在 Open WebUI 中，前往 **Admin Panel** > **Settings** > **Images**（管理员面板 > 设置 > 图像）。

2. **配置图像编辑：**
    - 在 **Edit Image**（编辑图像）部分下，将 **Image Edit Engine**（图像编辑引擎）设置为 `ComfyUI`。
    - **Model**（模型）：选择用于编辑任务的模型。
    - **Image Size**（图像尺寸）：指定输出图像所需的 resolution。
    - **ComfyUI Base URL** 和 **API Key**：这些字段与图像生成设置共享。
    - **ComfyUI Workflow**：上传专为图像编辑任务设计的独立工作流文件。过程与图像生成相同。
    - **映射工作流节点**：图像编辑有五个可配置参数，其默认值与生成有所不同：

    | 参数 | 默认键名 (Key) | 是否必填 | 描述 |
    |-----------|-------------|----------|-------------|
    | Image* | `image` | 是 | 待编辑的输入图像 |
    | Prompt* | `prompt` | 是 | 编辑提示词文本 |
    | Model | `unet_name` | 否 | 扩散模型名称 |
    | Width | `width` | 否 | 输出图像宽度 |
    | Height | `height` | 否 | 输出图像高度 |

    **注意：** 与图像生成不同，编辑不支持负向提示词、步数、种子或批次大小（batch size）参数。

    ![Screenshot of the Open WebUI Images settings page with ComfyUI selected for image editing.](/images/image-generation-and-editing/comfyui-editing-settings.png)

![Screenshot of an image being edited in the chat using ComfyUI.](/images/image-generation-and-editing/comfyui-edit-image-in-chat.png)

### 深入剖析：将 ComfyUI 节点映射到 Open WebUI {#deeper-dive-mapping-comfyui-nodes-to-open-webui}

理解节点 ID 映射通常是将 ComfyUI 与外部服务（如 Open WebUI）集成时遇到的最大障碍。通过 API 集成 ComfyUI 需要将 Open WebUI 的通用控件（例如 “Model”、“Width”、“Prompt”）映射到静态 ComfyUI 工作流 JSON 内部的特定节点输入。

#### 将工作流节点映射到 Open WebUI {#mapping-workflow-nodes-to-open-webui}

Open WebUI 的 **ComfyUI Workflow Nodes** 部分允许您将通用控件映射到静态 ComfyUI 工作流 JSON 中的特定节点输入。每一行有两个字段：

| 字段 | 描述 | 示例 |
|-------|-------------|---------|
| **Key** (左侧) | 节点 `inputs` 块中的输入参数名称 | `text`, `ckpt_name`, `seed` |
| **Node Ids** (右侧) | 要映射的目标节点 ID，多个用逗号分隔 | `6` 或 `1, 2, 3` |

#### 在 ComfyUI 中识别节点 ID 与输入键 {#identifying-node-ids-and-input-keys-in-comfyui}

在配置 Open WebUI 之前，您必须直接在文本编辑器中检查导出的工作流 JSON 文件。节点 ID 是 ComfyUI 用于在 JSON 结构中唯一标识该节点的数字。JSON 对象中的顶级键就是节点 ID。

![Screenshot of the ComfyUI interface with a node selected, highlighting the node ID in the properties panel.](/images/image-generation-and-editing/comfyui-node-mapping.png)

**识别输入键 (参数名称)**

Key 是该节点的 JSON 结构内部您需要控制的精确变量名称（例如 `seed`, `width`, `ckpt_name`）。

1. **检查 JSON**：查看您的 API 工作流 JSON（`workflow_api.json`）。
2. **寻找节点 ID**：定位到对应节点 ID 的部分（例如 `"37"`）。
3. **识别键名 (Key)**：在 `"inputs"` 块中，找到您想要控制的变量。

**示例：CheckpointLoaderSimple 节点 (ID 37)**

```json
"37": {
  "inputs": {
      "ckpt_name": "qwen_image_fp8_e4m3fn.safetensors"
  },
  "class_type": "CheckpointLoaderSimple",
  "_meta": {
    "title": "Load Checkpoint"
  }
},
```

**示例：KSampler 节点 (ID 3)**

```json
"3": {
  "inputs": {
      "seed": 42,
      "steps": 20,
      "cfg": 8.0,
      "sampler_name": "euler",
      "scheduler": "normal",
      "denoise": 1.0
  },
  "class_type": "KSampler",
  "_meta": {
    "title": "KSampler"
  }
},
```

![Screenshot of the ComfyUI interface with the KSampler node selected, highlighting the node ID and the 'seed' and 'steps' input fields.](/images/image-generation-and-editing/comfyui-unet-name-node.png)

#### 按任务类型划分的默认键值 {#default-key-values-by-task-type}

**图像生成：**
- Prompt (提示词): `text`
- Model (模型): `ckpt_name`
- Width (宽度): `width`
- Height (高度): `height`
- Steps (步数): `steps`
- Seed (种子): `seed`

**图像编辑：**
- Image (图像): `image`
- Prompt (提示词): `prompt`
- Model (模型): `unet_name`
- Width (宽度): `width`
- Height (高度): `height`

#### 示例：映射 KSampler 种子 {#example-mapping-ksampler-seed}

假设您想控制 KSampler 节点中的 `seed`，该节点的 ID 为 `3`。在 Open WebUI 设置的 `Seed` 部分：

| 键名 (Key) | 节点 ID (Node Ids) |
|-----|----------|
| `seed` | `3` |

#### 处理多个节点 ID {#handling-multiple-node-ids}

如果多个节点需要相同的值（例如，种子应用到多个采样器），请提供以逗号分隔的 ID：

| 键名 (Key) | 节点 ID (Node Ids) |
|-----|----------|
| `seed` | `3, 15, 22` |

#### 处理复杂/多模态节点（以 Qwen 为例） {#handling-complexmultimodal-nodes-qwen-example}

对于专业化节点，Key 可能不是简单的 text（文本）。

| 参数 | 键名 (Key) | 节点 ID (Node Ids) | 备注 |
|-----------|-----|----------|------|
| **Prompt** | `text` 或 `prompt` | `76` | 取决于节点类型 (CLIPTextEncode 还是 TextEncodeQwen) |
| **Model** | `ckpt_name` | `37` | 用于 CheckpointLoaderSimple |
| **Model** | `unet_name` | 视工作流而定 | 在某些工作流中用于 UNETLoader |
| **Image Input** | `image` | `78` | 该键将文件名传递给 LoadImage 节点 |

#### 排除不匹配错误 {#troubleshooting-mismatch-errors}

如果 ComfyUI 停滞或给出校验错误，请查阅日志和 JSON 结构：

| 错误类型 | 原因与调试 | 解决方案 |
|---------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Value not in list: ckpt_name: 'xyz.safetensors'` | 您映射了正确的节点 ID（例如 37），但传入的值（例如 `xyz.safetensors`）对于该节点类型而言不是有效的模型名称（例如，不小心将 VAE 模型发送给了 checkpoint 加载器）。 | 纠正在 Open WebUI 中为图像生成或编辑设置的模型名称，确保两个模型名称与 ComfyUI 节点所期待的模型类型相匹配。 |
| `Missing input <key>` | 您的工作流需要输入（例如 `cfg` 或 `sampler_name`），但 Open WebUI 没有发送值，因为该字段未被映射。 | 要么在工作流 JSON 中硬编码该值，要么将所需的输入键映射到正确的节点 ID。 |

通过细致地匹配节点 ID 和特定 Key，您可以确保 Open WebUI 在向 ComfyUI 提交提示词之前，能够正确重写工作流 JSON 中的默认值。

## 示例设置：Qwen 图像生成与编辑 {#example-setup-qwen-image-generation-and-editing}

本节提供关于设置 Qwen 模型进行图像生成和编辑的辅助指南。

### Qwen 图像生成 {#qwen-image-generation}

#### 模型下载 {#model-download}

- **扩散模型 (Diffusion Model)**: [qwen_image_fp8_e4m3fn.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/resolve/main/split_files/diffusion_models/qwen_image_fp8_e4m3fn.safetensors)
- **文本编码器 (Text Encoder)**: [qwen_2.5_vl_7b_fp8_scaled.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/resolve/main/split_files/text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors)
- **VAE**: [qwen_image_vae.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/resolve/main/split_files/vae/qwen_image_vae.safetensors)

#### 模型存储位置 {#model-storage-location}

```
📂 ComfyUI/
├── 📂 models/
│   ├── 📂 diffusion_models/
│   │   └── qwen_image_fp8_e4m3fn.safetensors
│   ├── 📂 vae/
│   │   └── qwen_image_vae.safetensors
│   └── 📂 text_encoders/
│       └── qwen_2.5_vl_7b_fp8_scaled.safetensors
```

#### Qwen 生成的工作流节点映射 {#workflow-node-mapping-for-qwen-generation}

| 参数 | 键名 (Key) | 节点 ID (Node Ids) |
|-----------|-----|----------|
| Prompt | `prompt` | (取决于您的工作流) |
| Model | `ckpt_name` | (checkpoint 加载器节点 ID) |

### Qwen 图像编辑 {#qwen-image-editing}

#### 模型下载（编辑） {#model-download-1}

- **扩散模型 (Diffusion Model)**: [qwen_image_edit_fp8_e4m3fn.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image-Edit_ComfyUI/resolve/main/split_files/diffusion_models/qwen_image_edit_fp8_e4m3fn.safetensors)
- **文本编码器 (Text Encoder)**: [qwen_2.5_vl_7b_fp8_scaled.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/resolve/main/split_files/text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors)
- **VAE**: [qwen_image_vae.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/resolve/main/split_files/vae/qwen_image_vae.safetensors)

#### 模型存储位置（编辑） {#model-storage-location-1}

```
📂 ComfyUI/
├── 📂 models/
│   ├── 📂 diffusion_models/
│   │   └── qwen_image_edit_fp8_e4m3fn.safetensors
│   ├── 📂 vae/
│   │   └── qwen_image_vae.safetensors
│   └── 📂 text_encoders/
│       └── qwen_2.5_vl_7b_fp8_scaled.safetensors
```

#### Qwen 编辑的工作流节点映射 {#workflow-node-mapping-for-qwen-editing}

| 参数 | 键名 (Key) | 节点 ID (Node Ids) |
|-----------|-----|----------|
| Image | `image` | (加载图像节点 ID) |
| Prompt | `prompt` | (文本编码器节点 ID) |
| Model | `unet_name` | (UNET 加载器节点 ID) |

## 示例设置：FLUX.1 图像生成 {#example-setup-flux-1-image-generation}

本节提供关于设置 FLUX.1 模型进行图像生成的辅助指南。

### FLUX.1 Dev {#flux-1-dev}

#### 模型下载 {#model-download-2}

- **扩散模型 (Diffusion Model)**: [flux1-dev.safetensors](https://huggingface.co/black-forest-labs/FLUX.1-dev/resolve/main/flux1-dev.safetensors)
- **文本编码器 1 (Text Encoder 1)**: [clip_l.safetensors](https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/clip_l.safetensors?download=true)
- **文本编码器 2 (Text Encoder 2)**: [t5xxl_fp16.safetensors](https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/t5xxl_fp16.safetensors?download=true) (推荐在您的 VRAM 大于 32GB 时使用)
- **VAE**: [ae.safetensors](https://huggingface.co/black-forest-labs/FLUX.1-schnell/resolve/main/ae.safetensors?download=true)

#### 模型存储位置 {#model-storage-location-2}

```
📂 ComfyUI/
├── 📂 models/
│   ├── 📂 diffusion_models/
│   │   └── flux1-dev.safetensors
│   ├── 📂 vae/
│   │   └── ae.safetensors
│   └── 📂 text_encoders/
│       ├── clip_l.safetensors
│       └── t5xxl_fp16.safetensors
```

### FLUX.1 Schnell {#flux-1-schnell}

#### 模型下载 {#model-download-3}

- **扩散模型 (Diffusion Model)**: [flux1-schnell.safetensors](https://huggingface.co/black-forest-labs/FLUX.1-schnell/resolve/main/flux1-schnell.safetensors)
- **文本编码器 1 (Text Encoder 1)**: [clip_l.safetensors](https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/clip_l.safetensors?download=true)
- **文本编码器 2 (Text Encoder 2)**: [t5xxl_fp8_e4m3fn.safetensors](https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/t5xxl_fp8_e4m3fn.safetensors?download=true) (推荐在您的 VRAM 大于 32GB 时使用)
- **VAE**: [ae.safetensors](https://huggingface.co/black-forest-labs/FLUX.1-schnell/resolve/main/ae.safetensors?download=true)

#### 模型存储位置 {#model-storage-location-3}

```
📂 ComfyUI/
├── 📂 models/
│   ├── 📂 diffusion_models/
│   │   └── flux1-schnell.safetensors
│   ├── 📂 vae/
│   │   └── ae.safetensors
│   └── 📂 text_encoders/
│       ├── clip_l.safetensors
│       └── t5xxl_fp8_e4m3fn.safetensors
```

## 与 SwarmUI 一起配置 {#configuring-with-swarmui}

SwarmUI 使用 ComfyUI 作为其后端。为了使 Open WebUI 能与 SwarmUI 配合工作，您必须将 `ComfyBackendDirect` 附加到 `ComfyUI Base URL` 后面。此外，您需要配置 SwarmUI 启用局域网（LAN）访问。完成上述调整后，设置 SwarmUI 与 Open WebUI 协同工作的步骤将与上文所述的 ComfyUI 图像生成步骤完全相同。
![Install SwarmUI with LAN Access](/img/docs/img_docs_208de61a_a6567e13-1ced-4743-8d8e-be5262.png)

### SwarmUI API URL {#swarmui-api-url}

您将输入的作为 ComfyUI Base URL 的地址将类似于：`http://<your_swarmui_address>:7801/ComfyBackendDirect`
