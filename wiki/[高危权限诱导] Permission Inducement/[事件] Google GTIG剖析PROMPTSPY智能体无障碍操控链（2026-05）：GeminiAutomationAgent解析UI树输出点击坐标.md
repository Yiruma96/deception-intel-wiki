# Google GTIG剖析PROMPTSPY智能体无障碍操控链（2026-05）：GeminiAutomationAgent解析UI树输出点击坐标

- **追踪批次**：`Hop-191A`（Android 高危权限诱导专项）
- **涉及地区**：全球
- **披露/更新时间**：2026-05-11
- **§0 准入自检**：具备完整App/界面诱骗环节（PROMPTSPY在端侧诱骗获取无障碍权限后，通过GeminiAutomationAgent持续序列化当前屏幕XML UI层级发送至大模型API，将自然语言推理实时解析为屏幕空间坐标与Android无障碍点击/手势指令实现跨机型自适配劫持），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Google Threat Intelligence Group（GTIG）于2026年5月发布AI威胁追踪报告，深度拆解Android恶意软件`PROMPTSPY`的核心自动化架构。与传统依赖硬编码控件ID或固定像素坐标的无障碍木马不同，`PROMPTSPY`在受感染设备本地嵌入`GeminiAutomationAgent`自主闭环，持续将受害者当前界面的XML UI树序列化并连同攻击者目标提示词提交至Google Gemini API，再将大模型返回的自然语言推理动态解析为可执行的屏幕空间坐标与Android Accessibility无障碍操作指令，从而在不针对特定手机品牌定制脚本的前提下完成跨ROM与跨系统版本的UI劫持、权限自授与持久化保活。

## 2. 端侧四阶段交互链

1. **伪装App侧载与无障碍授权诱导**：恶意样本通过高仿常用应用诱导受害者侧载并开启Android无障碍服务，为端侧UI树采集与自动化注入打通通道。
2. **实时XML UI层级序列化与云端推理**：`GeminiAutomationAgent`持续提取前台界面XML控件树并随预设攻击目标发送至大模型API（对应MITRE ATLAS `AML.T0102`）。
3. **自然语言推理转空间坐标与无障碍指令**：端侧解析引擎将大模型输出的下一步界面操作动态转换为精确屏幕坐标及`dispatchGesture`/无障碍点击序列，自适应不同厂商ROM设置页布局。
4. **动态绕过防卸载与持久化接管**：在遭遇陌生系统弹窗或卸载界面时实时请求LLM重新规划规避路径，维持后台驻留与远控通道活跃。

## 3. 核心要点提炼

- 标志Android无障碍木马从“硬编码控件规则”跨越至“端云协同LLM实时视觉/UI树规划”，显著突破OEM厂商界面差异化防线。
- GTIG将其攻击技战术映射至MITRE ATLAS框架（`AML.T0102`生成恶意指令、`AML.T0072`反向Shell等），提供标准化威胁建模视角。
- 监测无障碍服务进程频繁读取全量UI树并同步向外部LLM API外发XML序列化文本是识别AI驱动木马的高置信度特征。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对非官方来源侧载且同时包含无障碍服务声明与大模型API SDK/HTTP直连特征的APK执行高危安装拦截。
- **HSDR（端侧行为检测）**：建立“无障碍进程高频调用`getRootInActiveWindow()`序列化全屏XML -> 向外部大模型API外发结构化UI树 -> 紧接着执行`dispatchGesture`模拟点击系统设置页”的AI自动化劫持告警。
- **page-tagger（界面语义识别）**：在系统设置、应用管理与最近任务锁定等高敏页面中标记自动化手势注入轨迹，识别非人类自然节奏的精准坐标点击。
- **3B Agent（端侧智能决策）**：一旦捕获无障碍服务向外网API传输当前屏幕界面树结构，立即熔断该应用的无障碍绑定权限并弹窗提示AI自动化控屏风险。

## 5. 一手验证来源

- [GTIG AI Threat Tracker: Adversaries Leverage AI for Vulnerability Exploitation, Augmented Operations, and Initial Access - Google Cloud Blog](https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access)
