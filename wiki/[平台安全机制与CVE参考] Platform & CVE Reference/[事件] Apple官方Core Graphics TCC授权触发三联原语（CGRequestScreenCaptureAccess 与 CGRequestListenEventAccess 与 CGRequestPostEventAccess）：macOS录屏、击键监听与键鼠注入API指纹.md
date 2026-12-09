# [事件] Apple官方Core Graphics TCC授权触发三联原语（CGRequestScreenCaptureAccess 与 CGRequestListenEventAccess 与 CGRequestPostEventAccess）：macOS录屏、击键监听与键鼠注入API指纹

* **攻击类型**：系统 TCC 隐私授权诱导与远控接管原语（非白名单 macOS 二进制滥用 Core Graphics 三组预检与授权请求 API 轮询驱动系统 TCC 弹窗，获取屏幕录制、全局输入监控与合成键鼠事件注入能力）
* **活跃时间与地区**：2026 年 6 月整理归档（对应 Apple Core Graphics 自 `macOS 10.15+` 起引入并持续生效的 TCC 授权 API 规范） · 全球 macOS 终端 · Apple 官方 API 文档未披露在野具体发案数、感染量或涉案金额
* **涉事软件与样本**：涉及平台为 macOS（`10.15+`）；核心系统框架与 API 符号指纹为 `Core Graphics` 下的三组对称预检/请求原语及关联事件服务函数：
  * 屏幕录制（Screen Capture）授权原语：`func CGPreflightScreenCaptureAccess() -> Bool` 与 `func CGRequestScreenCaptureAccess() -> Bool`
  * 全局输入监控（Input Monitoring / 击键监听）授权原语：`func CGPreflightListenEventAccess() -> Bool` 与 `func CGRequestListenEventAccess() -> Bool`
  * 合成事件注入（Accessibility / 键鼠控屏注入）授权原语：`func CGPreflightPostEventAccess() -> Bool` 与 `func CGRequestPostEventAccess() -> Bool`
  * 同页关联的 Quartz 事件监听与注入/截屏能力接口：`CGEvent.tapCreate(tap:place:options:eventsOfInterest:callback:userInfo:) -> CFMachPort?`、`CGEvent.tapCreateForPid(pid:place:options:eventsOfInterest:callback:userInfo:) -> CFMachPort?`、`CGEvent.tapCreateForPSN(processSerialNumber:place:options:eventsOfInterest:callback:userInfo:) -> CFMachPort?`、`CGEvent.post(tap:)`、`CGEvent.postToPid(_:)`、`CGEvent.keyboardGetUnicodeString(maxStringLength:actualStringLength:unicodeString:)`、`CGGetEventTapList(_:_:_:)`、`CGWindowListCopyWindowInfo(_:_:)` 及已弃用的 `CGPostKeyboardEvent(_:_:_:)`；官方文档未披露具体在野恶意软件样本包名、TeamID、钓鱼域名或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装功能组件引流落地

* **行为序列与强迫交互**：
  1. 本条目依据 Apple Developer 官方文档 *Core Graphics Functions* 与 *CGRequestScreenCaptureAccess()* 梳理 macOS 平台用于程序化检测与拉起三大高危交互级 TCC（Transparency, Consent, and Control）权限的核心 API 指纹；官方文档为系统函数参考，未收录特定在野恶意软件的分发页面或话术原文。
  2. 在 macOS 远控木马、假会议驱动、伪装加密钱包或效率工具等诱导场景中，非专业录屏/远控/辅助工具类二进制落地运行后，往往需要同时突破「屏幕录制」「输入监控」与「辅助功能（合成事件注入）」三道 TCC 隔离墙才能实现完整控屏与窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：循环调用 CGPreflight* 探测当前 TCC 授权态

* **行为序列与强迫交互**：
  1. 依据 Apple *Core Graphics Functions* 官方函数列表，macOS 向应用提供了三组分别用于静默检查当前进程是否已获相应 TCC 权限的预检接口：
     * `CGPreflightScreenCaptureAccess() -> Bool`：检查是否已获屏幕录制（Screen Recording）权限；
     * `CGPreflightListenEventAccess() -> Bool`：检查是否已获全局输入事件监听（Input Monitoring）权限；
     * `CGPreflightPostEventAccess() -> Bool`：检查是否已获合成键鼠事件投递（Accessibility / Post Event）权限。
  2. 在典型的诱导授权模式中，恶意二进制在启动后循环轮询上述三个 `CGPreflight*` 接口；只要任意一项返回 `false`，即判定尚未集齐三项交互接管权限，并持续停留在诱导引导状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：触发 CGRequest* 三联原语并叠加引导弹窗催促勾选

* **行为序列与强迫交互**：
  1. 当对应 `CGPreflight*` 返回 `false` 时，进程按序或分步调用对应的权限请求原语，向系统发起 TCC 授权弹窗与设置跳转：
     * `CGRequestScreenCaptureAccess() -> Bool`
     * `CGRequestListenEventAccess() -> Bool`
     * `CGRequestPostEventAccess() -> Bool`
  2. 配合系统弹窗，恶意应用常在前端叠加自定义分步高亮引导窗口（常以会议屏幕共享组件初始化、安全校验或驱动生效为借口），催促受害者前往「系统设置 → 隐私与安全性」的对应列表中逐一勾选开关放行当前进程，直至三组 `CGPreflight*` 均返回 `true`。
  3. 从端侧静态符号与动态行为检测视角看，非白名单常规工具同时导入 `CGRequestScreenCaptureAccess`、`CGRequestListenEventAccess`、`CGRequestPostEventAccess`（及对应 `CGPreflight*`）三联符号并持续轮询驱动引导窗，构成了极高置信度的 macOS TCC 诱权指纹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：集齐三联能力实施实时窥屏、击键窃听与键鼠控屏

* **行为序列与强迫交互**：
  1. 一旦三项 Core Graphics TCC 授权均获放行，恶意进程即可结合同一框架内的 Quartz Window Services 与 Quartz Event Services 接口同时激活三路高危能力：
     * **实时窥屏与窗口枚举**：借助屏幕录制授权配合 `CGWindowListCopyWindowInfo(_:_:)` 等接口捕获桌面画面、钱包助记词或网银操作界面；
     * **全局键盘击键捕获**：借助输入监控授权配合 `CGEvent.tapCreate(tap:place:options:eventsOfInterest:callback:userInfo:)` 与 `CGEvent.keyboardGetUnicodeString(...)` 监听全局按键与口令输入；
     * **远程合成键鼠控屏注入**：借助辅助功能/事件投递授权配合 `CGEvent.post(tap:)`、`CGEvent.postToPid(_:)`（或已弃用的 `CGPostKeyboardEvent(_:_:_:)`）向目标应用窗口注入鼠标点击与键盘输入，在受害者会话中自动化执行高危转账或二次扩权操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Core Graphics Functions | Apple Developer Documentation](https://developer.apple.com/documentation/coregraphics/core-graphics-functions)
  * [CGRequestScreenCaptureAccess() | Apple Developer Documentation](https://developer.apple.com/documentation/coregraphics/cgrequestscreencaptureaccess())
