# stable-diffusion-webui-localization-zh_Hans

简体中文翻译扩展，适用于 [stable-diffusion-webui](https://github.com/AUTOMATIC1111/stable-diffusion-webui)。

每 1 小时从翻译平台拉取快照。

翻译平台: https://translate.novelai.dev  
交流群：https://pd.qq.com/s/gi9dr6skp

## 选择文件

### 用于 [AUTOMATIC1111/stable-diffusion-webui](https://github.com/AUTOMATIC1111/stable-diffusion-webui)

- `zh-Hans (Stable)` 仅包含平台中标记已审阅的字串
- `zh-Hans (Testing)` 包含所有翻译平台内含有译文的字串

### 用于 [vladmandic/automatic](https://github.com/vladmandic/automatic)

> 警告：该分支目前较为臃肿、设计混乱，因此我们对该分支提供完整支持的优先级较低。我们不建议无特殊需求的用户使用此分支。

> 注意：由于 vladmandic 移除了常规语言文件加载渠道，您可能只能通过启动器“云端汉化”开关加载此文件。

> 提示：对于 vladmandic 提出的 [新的语言文件格式](https://github.com/vladmandic/automatic/blob/1666ee68ad3681d912f14e78a71c68a0db45dec4/html/locale_en.json)，我们认为其相较于当前格式没有任何优点，反而制造一些新问题，因此不予支持。

- `zh-Hans (Stable) [vladmandic]` 仅包含平台中标记已审阅的字串
- `zh-Hans (Testing) [vladmandic]` 包含所有翻译平台内含有译文的字串

## 安装

以下方式二选一：

- **（推荐）** 通过开启 [启动器](https://www.bilibili.com/video/BV1ne4y1V7QU) 高级选项内 “启用云端页面汉化” 开关。
- 通过安装扩展：
  - 国内：
    - `https://gitcode.net/overbill1683/stable-diffusion-webui-localization-zh_Hans.git`
    - `https://jihulab.com/hunter0725/stable-diffusion-webui-localization-zh_Hans.git`
  - 国际：`https://github.com/hanamizuki-ai/stable-diffusion-webui-localization-zh_Hans.git`

### 在 Forge Neo 中启用或恢复中文界面

如果升级时按 Forge Neo 的提示重建了 `config.json`，原来的语言选择也会丢失。在简体中文系统上，若配置中没有 `localization` 且 Forge 使用原始默认值，本扩展会默认加载 `zh-Hans (Stable)`，不会主动写入配置文件。

要手动指定语言，在 **Settings → User Interface → Localization** 选择 `zh-Hans (Stable)` 或 `zh-Hans (Testing)`，依次点击 **Apply settings** 和 **Reload UI**。要关闭翻译，请选择 `None` 并保存。扩展会保留已保存的语言选择，包括 `None`。

上述两个简体中文选项会在 Forge 中额外加载模型栏和预设编辑器的译文。补充译文与平台同步的语言文件分开存放，同一词条优先使用平台译文。
