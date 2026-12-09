# [事件] Objective-See逆向剖析macOS 26.4原生ClickFix粘贴防护与BlockBlock拦截⌘+V终端粘贴阻断Infiniti Stealer案

* **攻击类型**：ClickFix 社会工程剪贴板命令投毒诱导终端执行（借 Google 搜索结果与 LLM 输出诱导用户向 Terminal 粘贴恶意命令以零漏洞绕过 Gatekeeper 与 Notarization，投放 `Infiniti Stealer` 等窃密软件），及 Apple `macOS Tahoe 26.4` 原生 `xprotectd` 私有粘贴事件与 `BlockBlock` 粘贴防护逆向剖析
* **活跃时间与地区**：2026-02-16（Objective-See 率先在 `BlockBlock` 上线 ClickFix 防护）→ 2026-03-25（`macOS Tahoe 26.4` 推出原生 ClickFix 粘贴告警）→ 2026-03-27（`BlockBlock` 在野成功拦截新型 `Infiniti Stealer`）→ 2026-03-31（Patrick Wardle 发布《No Paste for You!》深度逆向报告；Koh Nakagawa 与 Ferdous Saljooki 协同披露关键线索） · 全球 macOS 与 Windows 终端（重点观察 macOS 26.3 至 macOS Tahoe 26.4） · 原文未统计具体受害终端总数
* **涉事软件与样本**：在野窃密家族 `Infiniti Stealer`；系统防护守护进程 `/usr/libexec/xprotectd`（LaunchDaemon 配置文件 `com.apple.security.xprotectd.plist`、特征标签 `com.apple.XProtect.PasteProtection` 与 FeatureFlag `CopyPasteBlocking`）、剪贴板守护进程 `/usr/libexec/pboard`（signing ID `"com.apple.pboard"`）、触发粘贴来源与目标示例 `com.apple.Safari`（pid 1507）→ `/System/Applications/Utilities/Terminal.app/Contents/MacOS/Terminal`（pid 684）；依赖私有权限 `com.apple.private.endpoint-security.client` 及 `com.apple.private.tcc.allow`（含 `kTCCServiceSystemPolicyAllFiles`、`kTCCServiceEndpointSecurityClient`）；开源端侧防护工具 `BlockBlock`。原文未披露恶意样本 SHA-256 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（Google 搜索结果与 LLM 输出投毒）

* **行为序列与强迫交互**：
  1. 攻击者不再依赖复杂漏洞链，而是通过中毒的 Google 搜索结果乃至大语言模型（LLM）响应输出渲染 ClickFix 社工页面，面向同时覆盖 macOS 与 Windows 用户的通用检索需求进行投毒。
  2. 在 2026 年 3 月下旬的在野攻击中，该类 ClickFix 诱导已被新型 macOS 窃密器 `Infiniti Stealer` 采用，诱骗用户在毫无防备的情况下接受“排障或操作步骤”指示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导复制恶意命令并绕过 Gatekeeper 与 Notarization

* **行为序列与强迫交互**：
  1. ClickFix 页面引导受害者点击复制一段恶意构造的终端命令（典型结构为利用 `base64 -d` 解码后直接通过管道送入 `bash` 等 Shell 执行，或携带下载窃密器载荷的脚本），并指示受害者打开本地 `Terminal`。
  2. 由于命令是由用户本人主动复制并粘贴到交互式终端会话中运行的，而非双击下载的独立应用包，整个过程可彻底绕过 macOS 系统级的 `Gatekeeper` 与 Apple 公证（`Notarization`）校验。
* **真实诱骗原话 / 界面文案**：

> **【报告中用于触发并验证粘贴防护的模拟 ClickFix 载荷原话】**
> * `echo 'ZWNobyAiQ2xpY2tGaXggdGVzdDogaGFybWxlc3MgcGF5bG9hZCBleGVjdXRlZCIK' | base64 -d | bash` （90 字节，自 Safari 复制并粘贴至 Terminal 用于复现 ClickFix 粘贴投毒路径）

#### 阶段 3：终端 `⌘+V` 粘贴瞬间拦截（`BlockBlock` 与 `macOS 26.4` `xprotectd` 双路径）

* **行为序列与强迫交互**：
  1. **开源端侧防线（`BlockBlock`）**：自 2026-02-16 起，`BlockBlock` 在用户会话层通过 `[NSEvent addGlobalMonitorForEventsMatchingMask:NSEventMaskKeyDown handler:...]` 监听 `⌘+V`（`NSEventModifierFlagCommand` + `"v"`）按键事件并审计剪贴板内容，于 2026-03-27 在野成功截断指向 `Infiniti Stealer` 的 ClickFix 粘贴执行。
  2. **系统原生防线（`macOS Tahoe 26.4` `xprotectd`）**：研究者在关闭 SIP（`csrutil disable`）与 AMFI（`nvram boot-args="amfi_get_out_of_my_way=1"`）的测试虚拟机中调试 `/usr/libexec/xprotectd`（并在 `sub_100020e7c` 跳过 `_csr_check(2)` 以保留 `CopyPasteBlocking` 开关），通过断点追踪 `es_subscribe` 与 `es_new_client`，证实 `xprotectd`（`PlatformMonitor` 队列）订阅了未公开事件 `ES_EVENT_TYPE_RESERVED_0`（148）与 `ES_EVENT_TYPE_RESERVED_1`（149）。
  3. 当从 `com.apple.Safari` 复制内容并尝试粘贴至 `Terminal.app` 时，`xprotectd` 注册于 `BBReaderQueue` 的回调（`0x10001ec94`）立即命中 `ES_EVENT_TYPE_RESERVED_1`（`0x95` / `149`、`ES_ACTION_TYPE_AUTH`），事件归因进程为剪贴板守护进程 `com.apple.pboard`（`/usr/libexec/pboard`），消息体 `es_event_paste_t` 完整携带来源进程、目标进程与剪贴板原文，随后触发 `PasteBlockAlertDisplayer` 弹窗阻断危险命令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：权限垄断边界与第三方安全工具调用受限

* **行为序列与强迫交互**：
  1. 研究者依据逆向还原的 `es_event_paste_t` 结构体编写独立监控客户端 `esClient`，若未授予私有权限，订阅 `RESERVED_0`/`RESERVED_1` 均会失败（`result=1`）。
  2. 核查 `/usr/libexec/xprotectd` 的代码签名权限可见，Apple 将 `ES_EVENT_TYPE_RESERVED_1`（149）绑定于私有权限 `com.apple.private.endpoint-security.client` 之后（仅测试虚拟机关闭 AMFI 并重签名注入该私有权限后方可成功 `result=0` 接收全部粘贴事件）。因此，第三方开源或商业安全工具（如 `BlockBlock`）目前仍无法在常规开启 SIP/AMFI 的生产环境中直接调用该系统级粘贴 `AUTH` 事件，只能继续依赖辅助功能与用户态按键监听方案防御 `Infiniti Stealer` 等 ClickFix 攻击。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`/usr/libexec/xprotectd` 关键字符串与 SIP / FeatureFlag 前置校验反编译逻辑**：
  ```text
  % strings - /usr/libexec/xprotectd | grep -i paste
  PasteContent
  PasteEvent
  es_event_paste_t
  PasteBlockAlertDisplayer
  [ApplePlatformTracer] Set deny-paste:
  [ApplePlatformTracer] Set paste summary:
  com.apple.XProtect.PasteProtection
  Prompting user about blocked paste event
  Paste into terminal
  ```
  `sub_100020e7c` 先调用 `_csr_check(2)` 检验 SIP 是否开启（SIP 关闭则直接将 `pasteProtectionEnabled` 置 `0` 禁用粘贴防护），开启时再查询 `FeatureFlags.isFeatureEnabled("CopyPasteBlocking")`。
* **`xprotectd` 订阅未公开 ES 事件与私有 Entitlement 签名配置**：
  * `ContainerClient` 订阅 7 个常规 AUTH 事件：`0`（`ES_EVENT_TYPE_AUTH_EXEC`）、`9`（`AUTH_OPEN`）、`10`（`AUTH_RENAME`）、`11`（`AUTH_SIGNAL`）、`13`（`AUTH_UNLINK`）、`15`（`AUTH_MMAP`）、`68`（`AUTH_COPYFILE`）。
  * `PlatformMonitor` 订阅 3 个事件：`149`（`ES_EVENT_TYPE_RESERVED_1`）、`148`（`ES_EVENT_TYPE_RESERVED_0`）、`15`（`ES_EVENT_TYPE_AUTH_MMAP`）。
  * `codesign -d --entitlements - /usr/libexec/xprotectd` 关键私有权限：
    * `com.apple.developer.endpoint-security.client = true`
    * `com.apple.private.endpoint-security.client = true`
    * `com.apple.private.endpointsecurity.publisher = true`
    * `com.apple.private.tcc.allow = [kTCCServiceSystemPolicyAllFiles, kTCCServiceEndpointSecurityClient]`
* **逆向还原的 `es_event_paste_t` 结构体（`ES_EVENT_TYPE_RESERVED_1` / `149`）及 `esClient` 实测捕获输出**：
  ```c
  // es_event_paste_t
  // based on reverse engineering...
  typedef struct {
      audit_token_t     source_token;       // +0x00 — source app
      es_process_t*     source_process;     // +0x20 — source es_process_t *
      audit_token_t     target_token;       // +0x28 — target app
      es_process_t*     target_process;     // +0x48 — target es_process_t *
      es_process_t*     target_responsible; // +0x50 — target responsible process
      es_string_token_t source_bundle_id;   // +0x58 — source bundle identifier
      uint64_t          unknown_1;          // +0x68
      uint64_t          unknown_2;          // +0x70
      es_string_token_t paste_contents;     // +0x78 — actual pasteboard data
  } es_event_paste_t;
  ```
  ```text
  # sudo ./esClient
  subscribing to RESERVED_1 (type=149): success (result=0)

  [*] event type: 149
  action_type: AUTH
  resp. process: /usr/libexec/pboard

  es_event_paste_t:
     paste source pid: 1507
     paste source bundle: com.apple.Safari

     paste target pid: 684
     paste target path: /System/Applications/Utilities/Terminal.app/Contents/MacOS/Terminal

     paste contents (90 bytes): echo 'ZWNobyAiQ2xpY2tGaXggdGVzdDogaGFybWxlc3MgcGF5bG9hZCBleGVjdXRlZCIK' | base64 -d | bash
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [No Paste for You! - Objective-See's Blog](https://objective-see.org/blog/blog_0x87.html)
