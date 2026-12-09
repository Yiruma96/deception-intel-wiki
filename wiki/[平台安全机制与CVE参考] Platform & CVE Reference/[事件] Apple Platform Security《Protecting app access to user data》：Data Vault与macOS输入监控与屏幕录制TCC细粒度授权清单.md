# [事件] Apple Platform Security《Protecting app access to user data》：Data Vault与macOS输入监控与屏幕录制TCC细粒度授权清单

* **攻击类型**：高危权限诱导 / `Data Vault` 隔离与 macOS 高危隐私权限（TCC）授权诱导基准分析（依据 Apple 官方应用数据访问保护规范，系统梳理 `Data Vault` 跨进程数据隔离机制以及 macOS 专属的“输入监控”与“屏幕录制”两项高敏交互控制面）
* **活跃时间与地区**：覆盖 iOS 13.4 / iPadOS 13.4 启用全量第三方应用 `Data Vault` 保护起至 2024 年 12 月及持续演进 · 全球范围（Apple 全生态通用隐私控制规范；原文为官方平台安全文档，未披露单一案件发案数或涉案金额）
* **涉事软件与样本**：对照基准为 Apple 应用数据保护与隐私控制架构（`Data Vault` 内核级数据访问隔离、iOS/iPadOS/macOS/visionOS 跨平台隐私与安全性控制项，以及 macOS 专有的“系统设置 > 隐私与安全性”下 `Input monitoring` 输入监控与 `Screen recording` 屏幕录制开关）；对抗对象为冒充远程协作、屏幕标注、效率工具或虚假会议客户端、通过图文向导诱导用户手动开启 `Input monitoring` 与 `Screen recording` 权限的 macOS 远控与窃密应用（原文未披露具体恶意样本包名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Data Vault 内核级数据隔离阻断无授权跨应用窃取

* **行为序列与强迫交互**：
  1. 根据 Apple《Protecting app access to user data》，Apple 在操作系统内核层面引入 `Data Vault` 保护机制，通过严格限制其他进程对目标应用存储数据的访问来保护敏感信息，即使发起访问请求的进程本身未受沙盒限制（unsandboxed processes），也无法越权读取受 `Data Vault` 保护的数据。
  2. 自 iOS 13.4 和 iPadOS 13.4 起，所有第三方应用的数据均自动纳入 `Data Vault` 保护范围；在 macOS 及全生态中，涉及用户个人隐私和系统交互的数据同样由系统隐私框架强制隔离开来，未经授权的应用无法直接读取其他应用内部数据或捕获全局用户输入与屏幕画面。
  3. 因此，恶意程序在落地后难以靠纯技术漏洞直接跨沙盒窃密，必须转向诱骗用户通过系统“隐私与安全性”授权机制主动放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪装业务功能需求并指引用户进入隐私与安全性设置面

* **行为序列与强迫交互**：
  1. Apple 官方明确规定，用户可在“系统设置”（或“设置”）的“隐私与安全性”面板中集中查看各应用请求访问过哪些个人数据与系统能力，并可随时授予或撤销后续访问权限。
  2. 在跨平台受控清单中，iOS、iPadOS、macOS 与 visionOS 均共同管控日历（Calendars）、相机（Camera）、通讯录（Contacts）、麦克风（Microphone）、照片（Photos）、提醒事项（Reminders）与语音识别（Speech recognition）等访问权限；iOS、iPadOS 与 visionOS 还额外管控蓝牙、家庭（Home）、媒体与 Apple Music、运动与健身、本地网络、近距离交互（Nearby Interactions）及专注模式（Focus）。
  3. 针对 macOS 平台特有的全局权限模型，恶意应用常伪装成远程协助、快捷键增强、屏幕录制批注或会议客户端，首次运行即弹出内置引导页面，借口“开启屏幕共享”“启用全局快捷键”或“完成驱动初始化”，指引用户打开“系统设置 > 隐私与安全性”页面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：精准诱导开启 macOS 专属“输入监控”与“屏幕录制”开关

* **行为序列与强迫交互**：
  1. Apple 官方在《Protecting app access to user data》中专门单列了 macOS 平台独有的两项高危全局交互控制项：
     * **输入监控（Input monitoring）**：控制允许监控与捕获全局键盘击键（keyboard strokes）等输入事件的应用程序；
     * **屏幕录制（Screen recording）**：控制允许捕获静态屏幕截图（still screenshots）及动态屏幕视频录制（video recordings）的应用程序。
  2. 恶意应用利用用户对这两项专业权限实际影响范围不熟悉的弱点，在向导弹窗中以分步图文指示用户分别找到对应的应用开关，手动勾选或打开 `Input monitoring` 与 `Screen recording` 授权，并提示按系统要求重新启动应用使权限生效。
  3. 由于这两项授权完全经由系统原生隐私控制面板完成确认，所有操作在系统日志层面均表现为机主显式同意的合法 TCC 授权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：合法授权掩护下的全局键盘记录与持续静默截屏收割

* **行为序列与强迫交互**：
  1. 一旦用户按向导勾选并重启恶意应用，该应用即在无需任何内核提权或沙盒逃逸漏洞的前提下，通过合法接口持续记录全系统范围内的键盘击键内容（涵盖登录密码、账户口令、聊天信息与金融输入）并静默抓取全屏图像与操作视频外传。
  2. 依据 Apple 官方隐私控制规范，用户虽可在“系统设置 > 隐私与安全性”中随时撤销已授予的权限，但若端侧未能在首次授权引导环节阻断非可信应用对 `Input monitoring` 与 `Screen recording` 的组合索权，敏感信息往往在权限生效后短时间内即遭窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Protecting app access to user data - Apple Support](https://support.apple.com/guide/security-pdf/protecting-app-access-to-user-data-secc01781f46/web)
