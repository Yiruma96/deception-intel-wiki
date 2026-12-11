# [事件] Google GTIG剖析PROMPTSPY智能体无障碍操控链（2026-05）：GeminiAutomationAgent解析UI树输出点击坐标

* **攻击类型**：Android AI 智能体驱动无障碍控屏木马 / 透明覆盖层防卸载劫持 / 生物特征与锁屏凭据重放
* **活跃时间与地区**：2026 年 5 月 12 日 Google Threat Intelligence Group（GTIG）发布报告深入披露（此前由 ESET 首次公开发现） · 全球（Google 已禁用关联恶意资产；Google Play 未发现含 PROMPTSPY 的上架应用）
* **涉事软件与样本**：
  * **恶意家族**：`PROMPTSPY`（Android 后门木马）
  * **核心模块与调用服务**：`GeminiAutomationAgent`（内嵌自主交互智能体类）、`AppProtectionDetector`（防卸载透明遮罩模块）、`TcpClient`（反向 TCP 隧道模块）；调用 `generativelanguage.googleapis.com` 的 `gemini-2.5-flash-lite` 模型及 Firebase Cloud Messaging（FCM）、VNC 中继服务器
  * **高危权限与系统能力**：Android 无障碍服务（Accessibility API，用于抓取全量屏幕 UI 树并注入 `CLICK`、`SWIPE` 手势）、系统悬浮窗/覆盖层（在“卸载”按钮上方渲染不可见遮罩吞噬触控事件）、锁屏手势/PIN 重放、FCM 后台唤醒保活
  * **MITRE ATLAS / ATT&CK 映射**：`AML.T0016.002`（Obtain Capabilities: Generative AI）、`AML.T0040`（AI Model Inference API Access）、`AML.T0103`（Deploy AI Agent）、`AML.T0102`（Generate Malicious Commands）、`AML.T0072`（Reverse Shell）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：非官方渠道侧载与无障碍/基础访问权限获取

* **行为序列与强迫交互**：
  1. 根据 GTIG 检测结果，Google Play 官方商店中未发现包含 `PROMPTSPY` 的应用，恶意程序通过第三方渠道落地设备后，以获取 Android 无障碍服务权限（Accessibility API）为前置条件建立端侧界面读取与模拟手势控制通道（默认开启 Google Play Protect 的设备可对已知版本进行自动拦截）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端侧 UI 树序列化与越狱提示词驱动云端大模型推理

* **行为序列与强迫交互**：
  1. `PROMPTSPY` 在受感染的 Android 设备本地运行名为 `GeminiAutomationAgent` 的自主智能体模块，不再依赖传统木马针对特定手机品牌硬编码控件 ID 或固定像素坐标。
  2. 该模块通过 Android Accessibility API 实时读取当前可见界面的用户界面层级，将其序列化为类 XML（XML-like）结构文本。
  3. 恶意模块将硬编码的系统提示词、动态拼接的“攻击目标（User Goal）”以及实时界面 XML 树，以 `"JSON Mode"` 通过 HTTP POST 请求发送至 `generativelanguage.googleapis.com` 调用 `gemini-2.5-flash-lite` 模型。
  4. 为绕过大模型安全护栏，硬编码提示词首先为模型设定一个良性人设，随后要求其对目标 UI 控件边界执行空间几何计算，并附加一组用于抑制幻觉的“核心判断规则（Core Judgment Rules）”。
* **真实诱骗原话 / 界面文案**：

> **【提示词与大模型交互标签】**
> * 原文引号词：`"Core Judgment Rules"`（核心判断规则）、`"User Goal"`（用户目标，由独立例程拼接至提示词末尾）、`"JSON Mode"`（JSON 结构化输出模式）
>
> **【原文转述话术】**
> * `GeminiAutomationAgent` 使用硬编码提示词为大模型赋予一个无害的良性身份以绕过安全过滤，指示模型根据当前屏幕 XML 层级计算目标界面元素的几何边界坐标，并结合“核心判断规则”防止输出幻觉，最终围绕独立例程注入的“用户目标”生成下一步设备操控决策。

#### 阶段 3：结构化坐标解析与跨机型无障碍手势自动执行

* **行为序列与强迫交互**：
  1. `gemini-2.5-flash-lite` 模型依据当前界面结构与攻击目标返回结构化 JSON 响应，明确指定动作类型与屏幕空间坐标。
  2. `PROMPTSPY` 通过 `packed-switch` 指令解析返回的动作类型，调用无障碍手势接口模拟真实用户物理操作（如 `CLICK` 点击、`SWIPE` 滑动）。
  3. ESET 此前披露其利用 Gemini API 导航 Android 界面并将恶意应用锁定在“最近任务（recent apps）”列表中实现驻留；GTIG 进一步确认，由于“User Goal”并非写死在初始提示词中而是由外部例程动态传入，该 AI 组件具备通用可扩展性，可自主解读实时用户操作并自适应不同厂商 ROM 界面执行多类后续交互。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原文提及模型界面导航操作目标包括将恶意应用锁定于 Android `"recent apps"`（最近任务）列表，以及在防卸载场景下定位系统界面上的 `'Uninstall'`（卸载）按钮。

#### 阶段 4：隐形覆盖层防卸载对抗、生物特征重放与动态 C2 持久化

* **行为序列与强迫交互**：
  1. **隐形触控屏蔽防卸载**：当受害者试图卸载 `PROMPTSPY` 时，其 `AppProtectionDetector` 模块实时识别屏幕上 `'Uninstall'` 按钮的坐标位置，并在该按钮正上方渲染一层完全不可见的透明覆盖层作为“护盾”，静默拦截并吞噬受害者的点击触控事件，使卸载按钮表现得毫无反应。
  2. **凭据与解锁手势重放**：`PROMPTSPY` 能够采集受害者的生物特征及相关验证数据，并重放认证手势（个人识别码 PIN 或锁屏图案），从而在设备锁屏后重新夺回访问权并开展后续利用。
  3. **远程唤醒与高弹性配置轮换**：当受害者设备进入非活跃休眠状态时，攻击者可通过 Firebase Cloud Messaging（FCM）远程重新拉起后门；虽然初始配置采用硬编码基础设施与凭据，但 `PROMPTSPY` 支持在运行时通过 C2 通道动态更新关键组件配置（包括 Gemini API 密钥与 VNC 中继服务器地址），以应对基础设施被封堵后的持久化对抗。此外，`TcpClient` 模块可建立持久化自定义反向 TCP 隧道。

---


![阶段 4 实景（报告原图）：PromptSpy 反编译代码中的 Gemini 自动化循环初始化与简体中文调试日志](../../../../assets/report_screenshots/p1_perm/eset-info-canon-its-jp-75e70359b1_8affc9db.png)

### 真实样本静态逆向与代码对抗特征

* **AI 自主控屏闭环架构（`GeminiAutomationAgent`）**：
  * 端点与模型：`POST https://generativelanguage.googleapis.com/...`，指定 `gemini-2.5-flash-lite` 与 `"JSON Mode"`。
  * 提示词构造：良性人设越狱（`AML.T0054` / `AML.T0103`） + UI 边界空间数学计算指令 + `"Core Judgment Rules"` 防幻觉约束 + 运行时拼接 `"User Goal"` + Accessibility API 导出的 XML 化 UI 树。
  * 动作分发：使用 `packed-switch` 分支解析 JSON 返回中的操作类型与 `(x, y)` 空间坐标，映射为 `CLICK`、`SWIPE` 等无障碍模拟手势（`AML.T0102`）。
* **防卸载与远程持久化模块**：
  * `AppProtectionDetector`：动态定位 `'Uninstall'` 控件坐标并叠加不可见窗口拦截触控事件。
  * `TcpClient`：建立持久反向 TCP 隧道（`AML.T0072`）；支持经 C2 通道热更新 Gemini API Key 及 VNC 中继服务器；结合 FCM 推送在设备静默期唤醒后门。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GTIG AI Threat Tracker: Adversaries Leverage AI for Vulnerability Exploitation, Augmented Operations, and Initial Access - Google Cloud Blog](https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access)
* [ESET Japan / Canon-ITS — 生成AIを悪用した初のAndroidマルウェアPromptSpyの脅威](https://eset-info.canon-its.jp/malware_info/special/detail/260623.html)
* [ESET Research discovers PromptSpy, the first Android threat to use generative AI](https://www.eset.com/us/about/newsroom/research/eset-research-discovers-promptspy-first-android-threat-using-genai)
* [ESET Threat Report H1 2026: PromptSpy Android Malware - Aviatrix](https://aviatrix.ai/threat-research-center/eset-threat-report-h1-2026-promptspy-android-malware)
