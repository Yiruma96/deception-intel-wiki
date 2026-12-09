# [事件] 逾百项macOS敏感kTCCService单次点击放行风险与Endpoint Security新增TCC变更事件监控机制实证

* **攻击类型**：macOS 隐私权限诱导与 TCC（Transparency, Consent, and Control）授权机制滥用 · 单次系统弹窗放行绕过、恶意程序 TCC 探测及 Endpoint Security 内核事件监控盲区实证
* **活跃时间与地区**：2025 年 3 月 27 日由 Objective-See 创始人 Patrick Wardle 发布实证研究（实测环境为 macOS 15.4 developer beta 4 `24E5238a` 与 Xcode 16.3 beta 3） · 全球 macOS 终端（从系统 `tccd` 守护进程提取逾 100 项 `kTCCService*` 敏感权限服务标识）
* **涉事软件与样本**：
  * **系统守护进程与监控框架**：macOS TCC 守护进程 `/System/Library/PrivateFrameworks/TCC.framework/Support/tccd`、`EndpointSecurity` 框架（新增 `ES_EVENT_TYPE_NOTIFY_TCC_MODIFY` 事件与 `es_event_tcc_modify_t` 结构体）、系统日志工具 `eslogger tcc_modify`、`universalAccessAuthWarn.app`、`SecurityPrivacyExtension.appex` 及开源监控工程 `EndpointSecurity_TCC.xcodeproj`
  * **实证分析的在野恶意家族与对照软件**：`WindTape`（调用 `/usr/sbin/screencapture` 持续截屏）、`JokerSpy`（内置 `xcc` 组件探测 `FullDiskAccess`、`ScreenRecording`、`Accessibility` 权限）、历史 TCC 绕过样本 `ColdRoot` 与 `XCSSET`，以及对照测试工具 `TextEdit`、`KnockKnock` 与既有日志监控方案 `Kronos`
  * **涉及核心高危权限**：`kTCCServiceAccessibility`、`kTCCServiceScreenCapture`、`kTCCServiceAppleEvents`、`kTCCServicePasteboard`、`kTCCServiceSystemPolicyAllFiles`（完全磁盘访问）、`kTCCServiceCamera`、`kTCCServiceMicrophone`、`kTCCServiceAudioCapture`、`kTCCServiceRemoteDesktop` 等逾百项服务（原文未披露样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高成本漏洞绕过稀缺与转向「用户显式放行」策略

* **行为序列与强迫交互**：
  1. macOS 的 TCC 框架通过 `tccd` 管控逾 100 类隐私数据与外设访问权限（涵盖文稿目录、麦克风、摄像头、剪贴板、屏幕录制、辅助功能与远程桌面等）。
  2. 历史上仅少数样本采用漏洞或机制缺陷直接绕过 TCC（如早期 `ColdRoot` 尝试在旧版 macOS 上直接篡改 `TCC.db` 记录，或 `XCSSET` 利用零日漏洞绕过防护）；此类路径成本高且在野罕见。
  3. 绝大多数在野 macOS 恶意软件转而采用低成本的「用户放行」路径：直接或间接触发系统原生 TCC 授权提示，诱导用户主动批准访问。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：恶意进程探测 TCC 状态与触发原生单次弹窗授权

* **行为序列与强迫交互**：
  1. 部分恶意软件（如 `JokerSpy` 的 `xcc` 组件）落地后先主动探测宿主机的锁屏状态、当前活跃应用以及 `FullDiskAccess`、`ScreenRecording`、`Accessibility` 三项关键 TCC 权限授予情况。
  2. 另一些窃密木马（如 `WindTape`）直接拉起系统内置截屏工具 `/usr/sbin/screencapture` 尝试持续窃取屏幕画面；若处于可弹窗上下文，系统会弹出原生权限请求对话框。
  3. 只要处于正常操作流中的用户在单个 TCC 提示框中点击「Allow（允许）」，恶意程序即无需任何漏洞便合法获得受保护隐私资源的访问能力。
* **真实诱骗原话 / 界面文案**：

> **【原生 TCC 弹窗诱导点击动作】**
> * `"Allow"`（直译：允许——原文指出恶意程序往往仅需用户在一个 TCC 告警框上点击一次 `Allow` 即可轻松绕过防线）

#### 阶段 3：macOS 15.4 Endpoint Security 新增 TCC 事件捕获与实测行为

* **行为序列与强迫交互**：
  1. 此前 macOS 安全工具缺乏官方 TCC 变更遥测，只能像 `Kronos` 一样依赖易变的私有调试日志正则解析。
  2. macOS 15.4 在 Endpoint Security 中首次引入通知事件 `ES_EVENT_TYPE_NOTIFY_TCC_MODIFY`，当 TCC 权限被授予或撤销时由 `tccd` 触发，上报目标 `service`、`identity`、`update_type`、`instigator`、`responsible`、`right` 与 `reason` 字段（对照测试中，通过系统设置给 `KnockKnock` 授权或撤销完全磁盘访问均准确产生 `SystemPolicyAllFiles` 的 `Allowed`/`Denied` 记录，归因 `instigator` 为 `SecurityPrivacyExtension.appex`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：在野样本实测暴露的监控盲区与归因缺口

* **行为序列与强迫交互**：
  1. **终端启动恶意二进制归因断裂**：通过 Terminal 执行 `JokerSpy/xcc` 检测辅助功能权限时，虽触发了 `ES_EVENT_TYPE_NOTIFY_TCC_MODIFY`（`service: Accessibility`、`right: Denied`），但事件中 `identity` 仅记录为 `com.apple.Terminal`、`instigator` 为 `universalAccessAuthWarn`、`responsible` 为 `NULL`，全程缺失实际恶意进程 `xcc` 的信息，且 `reason` 被误标为 `ES_TCC_AUTHORIZATION_REASON_USER_SET`。
  2. **静默拒绝与 Entitlement 特权不可见**：运行 `WindTape` 拉起 `screencapture` 时，由于 `tccd` 未弹窗直接拒绝（日志记为 `Service kTCCServiceScreenCapture does not allow prompting; returning denied`），Endpoint Security 未投递任何 TCC 事件；同理，具备 `com.apple.private.tcc.allow` 权限声明的二进制也不会触发该事件。
  3. **缺乏同步阻断能力**：当前 macOS 15.4 beta 仅提供事后通知型事件（`NOTIFY`），尚无允许安全工具事前拦截用户误点授权的鉴权事件（`ES_EVENT_TYPE_AUTH_TCC_*`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **逾百项受保护 TCC 服务标识**：对 `/System/Library/PrivateFrameworks/TCC.framework/Support/tccd` 提取 `kTCCService*` 字符串可列出超 100 项权限定义，高敏感项集中于 `kTCCServiceAccessibility`、`kTCCServiceScreenCapture`、`kTCCServiceAppleEvents`、`kTCCServicePasteboard`、`kTCCServiceSystemPolicyAllFiles`、`kTCCServiceCamera`、`kTCCServiceMicrophone` 与 `kTCCServiceRemoteDesktop`。
* **macOS 15.4 Endpoint Security TCC 变更事件结构（`EndpointSecurity/ESMessage.h`）**：安全客户端需具备 `com.apple.developer.endpoint-security.client` 权限、root 身份及完全磁盘访问权限以订阅 `ES_EVENT_TYPE_NOTIFY_TCC_MODIFY`：

```c
typedef struct {
    es_string_token_t service;
    es_string_token_t identity;
    es_tcc_identity_type_t identity_type;
    es_tcc_event_type_t update_type;
    audit_token_t instigator_token;
    es_process_t *_Nullable instigator;
    audit_token_t *_Nullable responsible_token;
    es_process_t *_Nullable responsible;
    es_tcc_authorization_right_t right;
    es_tcc_authorization_reason_t reason;
} es_event_tcc_modify_t;
```

* **实测在野样本交互与探测特征**：
  * `JokerSpy` 的 `xcc` 模块在终端输出当前空闲时间、前台应用、锁屏状态及 `FullDiskAccess` / `ScreenRecording` / `Accessibility` 布尔权限状态，其辅助功能探测触发的 ES 事件仅暴露宿主 `com.apple.Terminal` 而隐藏真实子进程。
  * `WindTape` 通过调用系统原生 `/usr/sbin/screencapture` 企图静默截图，被 `tccd` 无弹窗拦截时不会触发 `ES_EVENT_TYPE_NOTIFY_TCC_MODIFY`，仅当从终端交互触发原生弹窗并由用户放行时才产生 `Denied` → `Allowed` 两条修改事件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TCCing is Believing: Over 100 kTCCService Entitlements, User-Acquiesced Bypass & Endpoint Security TCC Events - Objective-See](https://objective-see.org/blog/blog_0x7F.html)
