# [事件] ESET 实网追踪 TZRat 罗马尼亚与阿联酋行动：高仿 Chrome 加载页诱开无障碍后切 Coindisco 掩护并投射假低电量与黑屏遮罩录屏案

* **攻击类型**：高危权限诱导与隐蔽远控窃屏 · 侧载仿冒浏览器诱开无障碍服务、加密货币聚合页业务障眼法、自动化无线 ADB 配对（持久化 5555 端口）及 `scrcpy` 无图标录屏与防卸载对抗
* **活跃时间与地区**：2026 年 9 月底至 10 月初监测到活跃分发与少量设备失陷（ESET 研究员 Lukáš Štefanko 披露，The Hacker News 于 2026 年 12 月 2 日报道） · 罗马尼亚（Romania）与阿拉伯联合酋长国（U.A.E.） · 定量指标：
  - 遥测观察到自 2026 年 9 月底起出现少量受感染设备（small numbers of compromised devices）；
  - 内置 `38` 种语言词典，支持超过 `100` 条远控指令；
  - 文中同时列举近期活跃的 5 款 Android MaaS 远控木马商业生态指标：`Cellik` 月租 `$150`，`Oblivion RAT` 起价约 `$300/月`，`Octagon` 月租 `$1,400`（另含 `HyperRat` 与 `ZeroDayRAT`）。
* **涉事软件与样本**：
  - **恶意家族**：`TZRat`（以经济利益为动机的 Android 远控木马，代码与管理面板均含中文字符串，指向讲中文的威胁行为体）；
  - **仿冒应用与诱饵页面**：高仿 `Google Chrome` 加载界面（从未上架 Google Play 官方商店）；授权后展示英文版加密货币出入金聚合平台 `Coindisco` 网页作为障眼法；
  - **硬编码 C2 与关联基础设施**：主硬编码 C2 服务器 `v3.p9a[.]xyz`（通过 WebSocket 通道通信）；子域名 `v5.p9a[.]xyz` 解析至香港 IP `38.22.89[.]117`（该 IP 曾于 2026 年 8 月被标记为托管针对 iOS 18.4–18.7 的漏洞利用工具包 `DarkSword` 管理面板，但 ESET 暂未发现同一运营者同时使用 `DarkSword` 攻击 iOS 用户的证据）；
  - **内置持久化资源与合法工具**：静默音频文件 `res/raw/ka_silence.wav`（1% 音量循环播放保活）；开源投屏工具 `scrcpy`；Android 调试桥（ADB）本地 `5555` 端口；
  - **高危权限与系统权利**：`Accessibility Services`（无障碍服务）、`Device Administrator`（设备管理器权限）、开发者模式（Developer Mode）与无线调试/USB 调试（Wireless Debugging / USB Debugging）、全屏遮罩（假更新 / 低电量警告 / 纯黑屏）、相机、麦克风、定位与锁屏密码捕获；
  - 原文未披露具体 APK 包名或样本 SHA-256 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：非商店侧载落地与仿冒 Chrome 加载页诱骗

* **行为序列与强迫交互**：
  1. 2026 年 9 月底至 10 月初，针对罗马尼亚与阿联酋 Android 用户的攻击活动通过短信钓鱼（SMS phishing）、恶意广告（malvertising）或其他社会工程学手段诱导受害者从 Google Play 之外侧载安装恶意 APK（Google Play 从未上架过该木马）。
  2. 应用启动后渲染高仿 `Google Chrome` 浏览器加载界面，以浏览器初始化或流畅运行设置作为掩护，诱导受害者进入系统设置授予无障碍服务（Accessibility Services）权限。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Chrome 无障碍引导界面示意图原文（报告配图呈现）】**
> * `"SETUP / Enable Accessibility / Turn on accessibility in Settings for a smoother experience. / Chrome Installed apps"`（设置 / 启用无障碍 / 在设置中开启无障碍以获得更流畅体验 / Chrome 已安装应用）

#### 阶段 2：授权后秒切英文版 Coindisco 页面作业务障眼法

* **行为序列与强迫交互**：
  1. 一旦受害者授予无障碍权限，`TZRat` 的初始化配置流程立即在前端加载并展示英文版加密货币出入金聚合平台 `Coindisco` 页面（允许用户买卖数字资产的平台页面），以此充当正常业务障眼法稳住受害者，避免其察觉自己刚授权的是一款恶意程序。
  2. 同步地在后台连接硬编码 C2 域名 `v3.p9a[.]xyz` 注册本次感染会话，并建立 WebSocket 长连接信道等待指令下发。
* **真实诱骗原话 / 界面文案**：

> **【伪装 Coindisco 加密货币页面示意图原文（报告配图呈现）】**
> * `"Buy crypto in Romania / The easiest way to buy crypto in Romania. / Trusted providers / No hidden fees / Best rates / Buy crypto"`（在罗马尼亚购买加密货币 / 在罗马尼亚购买加密货币最简单的方式 / 可信服务商 / 无隐藏费用 / 最优汇率 / 购买加密货币）

#### 阶段 3：多语种自导航开启无线调试与 5555 端口常驻化

* **行为序列与强迫交互**：
  1. 依托内置包含 `38` 种语言的词典（phrasebook），`TZRat` 通过无障碍服务全自动操作设备系统设置，开启“开发者模式（developer mode）”并打开“USB 调试 / 无线调试（Wireless Debugging）”。
  2. 木马通过无障碍服务直接从屏幕上读取系统生成的 6 位无线调试配对码并完成设备与自身的自配对（self-pairing）。若在自动屏幕导航中遭遇意外阻碍，木马会将当前界面状态发送至远端服务器并依指示恢复操作（ESET 怀疑该环节可能接入了类似 `PromptSpy` 的 AI 智能体解析界面并生成操作步骤）。
  3. **固定 5555 端口持久化隧道**：随机无线调试端口会在网络切换或设置变更后失效，因此 `TZRat` 一旦配对成功，立即将本机 ADB 守护进程（ADB daemon）切换为监听固定端口 `5555` 的常驻模式（always-on mode），使其即使在切换不同 Wi-Fi、重启手机或受害者手动关闭无线调试开关后仍保持监听，并将本地 `5555` 端口流量经 C&C 信道中继回攻击者服务器，维持持续开发者调试会话。
* **真实诱骗原话 / 界面文案**：

> **【Android 系统无线调试界面流程项（报告配图呈现）】**
> * `"Wireless debugging / Use wireless debugging / Pair device with QR code / Pair device with pairing code"`（无线调试 / 使用无线调试 / 使用二维码配对设备 / 使用配对码配对设备）

![阶段 3 实景（报告原图）：TZRat 伪装 Chrome 诱导开启无障碍、Coindisco 罗马尼亚购币掩护页及无线调试配对界面示意图](../../../../assets/report_screenshots/p1_perm/thehackernews-com-dcf404bafb_a569feca.png)

#### 阶段 4：假低电量/黑屏/假更新遮罩掩护 `scrcpy` 窃屏与凭证窃取

* **行为序列与强迫交互**：
  1. 在操作员开展远控操作或与系统及其他敏感应用后台交互时，`TZRat` 按需在最顶层投射三种欺骗性全屏覆盖层（screen overlays）：**假系统更新（fake update）**、**虚假低电量警告（low battery warning）** 或 **纯黑屏（black screen）**，完全遮盖屏幕上的自动点击与切换过程。
  2. 与此同时，木马投递并启动开源工具 `scrcpy`，通过已建立的 ADB 开发者通道直接获取实时屏幕视频流（完全绕过常规录屏权限体系，无录屏弹窗与投屏图标）。
  3. 操作员通过 `v3.p9a[.]xyz` WebSocket 通道向木马下发逾 `100` 条指令，执行屏幕精准坐标点击、切回/开关自身无障碍权限、调用麦克风录音、相机拍照、位置追踪、屏幕截图、键盘记录、收集锁屏密码并远程解锁受控设备，以及直接执行任意 ADB shell 命令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（后台交互遮蔽覆层形态）】**
> * 当木马在后台与其他应用或系统交互时，会在前台向受害者展示“假更新（fake update）”、“低电量警告（low battery warning）”或纯“黑屏（black screen）”等屏幕覆盖界面（`"display various screen overlays, such as a fake update, a low battery warning, or just a black screen, while interacting in the background with other apps or the system"`）。

#### 阶段 5：设备管理器防卸载对抗与静默音频保活持久化

* **行为序列与强迫交互**：
  1. 为阻止受害者卸载，木马再次调用无障碍服务为自身激活 **设备管理器权限（device administrator rights）**；当检测到卸载确认弹窗弹出时，自动点击弹窗上的 `"Cancel"`（取消）按钮，并模拟返回上一屏幕操作持续干扰卸载流程。
  2. 为防止操作系统在后台清理或休眠木马进程，`TZRat` 以 `1%` 音量无限循环播放内置的静默音频文件 `res/raw/ka_silence.wav`，欺骗 Android 系统将该恶意应用识别为“正在活跃播放媒体（actively playing media）”，从而维持长期后台驻留。
* **真实诱骗原话 / 界面文案**：

> **【系统卸载对抗交互操作按钮】**
> * `"Cancel"`（取消 — 木马在卸载对话框弹出时利用无障碍服务自动点击该按钮以阻断移除）

---

### 真实样本静态逆向与代码对抗特征

* **隐蔽 ADB 提权与持久化隧道**：利用 `AccessibilityService` 读取屏幕 6 位无线调试配对码实现本机自配对（无需电脑端人工介入），随后将 ADB daemon 切换为固定端口 `5555` 的 always-on 模式，规避随机无线调试端口在 Wi-Fi 切换、重启或手动关闭无线调试开关时失效的问题，并将本地 `5555` 端口通过 C&C 信道转发给远端操作员；随后投递运行 `scrcpy` 绕过系统录屏授权与投屏提示图标。
* **多语种 UI 自动导航引擎与远程 AI 协同兜底**：样本内嵌涵盖 `38` 种语言的词典（phrasebook）以定位开发者选项、USB 调试与无线调试开关，并在屏幕导航失败时将当前屏幕状态发送至远端服务器请求指令（ESET 怀疑其服务端使用了与 `PromptSpy` 类似的 AI 智能体解析界面并生成操作步骤）。
* **静默媒体保活文件**：APK 资源目录内嵌静默音频 `res/raw/ka_silence.wav`，运行时以 `1%` 音量循环播放，触发 Android 媒体播放白名单机制防止被系统回收。
* **防卸载与反篡改循环**：借无障碍服务自授设备管理器权限（Device Administrator），实时捕获系统卸载对话窗并点击 `"Cancel"` 及执行返回上一页操作阻断人工移除。
* **C2 协议与中文特征**：样本代码与管理面板包含中文字符串；硬编码连接 `v3.p9a[.]xyz` 注册感染并通过 WebSocket 接收 `>100` 条远控指令；关联子域名 `v5.p9a[.]xyz` 解析至香港 IP `38.22.89[.]117`（曾于 2026 年 8 月被标记托管 `DarkSword` iOS 漏洞利用套件管理面板）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New TZRat Android Malware Silently Hijacks Phones with Fake Chrome Screen, Coindisco Decoy & Low-Battery/Black-Screen Overlays - The Hacker News](https://thehackernews.com/2026/12/new-tzrat-android-malware-silently.html)
