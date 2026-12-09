# [事件] OBTS v7深入剖析macOS XPC全局服务客户端校验缺失提权面与Endpoint Security对bootstrap_look_up的审计盲区

* **攻击类型**：macOS XPC 进程间通信越权与端侧审计绕过（全局服务客户端校验缺陷、免弹窗本地提权/数据窃取、Endpoint Security 连接事件审计盲区）
* **活跃时间与地区**：2024 年 10 月（Objective by the Sea v7 披露，回顾经典样本含 2020 年 `CVE-2020-0984` 及 `Twitch` 特权助手 0day）· 全球；未披露真实感染数量或涉案金额，技术覆盖 macOS 14+（Sonoma）XPC 事件监控与第三方特权助手。
* **涉事软件与样本**：案例涉及 `Microsoft AutoUpdate`（`CVE-2020-0984`）、`Twitch` 特权助手 0day、`1Password` Safari 扩展路径解析示例（`com.1password.safari.extension` → `com.1password.safari.extension.apple-extension-service`）、系统组件 `/sbin/launchd` 与 `/usr/bin/launchctl`；防御及检测工具为 `mac-wheres-my-bootstrap`（`github.com/Brandon7CC/mac-wheres-my-bootstrap/releases/`），涉及接口含 `es_event_xpc_connect_t`、`bootstrap_look_up(...)`、`xpc_pipe_create_from_port` 及 `xpc_pipe_routine`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：驻留终端与全局 XPC 服务枚举

* **行为序列与强迫交互**：
  1. 低权限恶意进程在 macOS 普通用户态落地后，探测并枚举系统内由 `/sbin/launchd` 管理的全局 XPC 服务（默认情况下，macOS 全局 XPC 服务对本机所有进程均处于可达状态）。
  2. 攻击者重点筛选由第三方厂商安装的高权限后台更新程序与特权助手服务，评估其连接鉴权实现是否完备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：利用客户端校验缺陷并绕过常规 XPC 事件监测

* **行为序列与强迫交互**：
  1. 当目标服务遗漏了严谨的客户端校验逻辑（如未完整校验证书链、Bundle ID/Team ID、版本防降级、Hardened Runtime/Library Validation 或 Audit Token），低权限恶意进程即可绕过访问控制向特权服务发起伪造调用。
  2. 在审计规避侧，研究者发现虽然 macOS Sonoma 新增了 Endpoint Security XPC 连接事件（`es_event_xpc_connect_t`），但通过底层 `bootstrap_look_up(...)` 接口查找并获取服务端口的操作不会触发常规 XPC 连接 ES 事件，造成端侧检测盲区。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：免弹窗本地提权与越权数据获取

* **行为序列与强迫交互**：
  1. 依托目标特权助手既有高权限上下文（如 `Microsoft AutoUpdate` 的 `CVE-2020-0984` 或 `Twitch` 特权助手 0day），低权限恶意载荷无需触发任何系统密码确认或 TCC 授权弹窗，即可直接完成本地权限提升（LPE）或越权读取受保护数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Bootstrap 宿主溯源与双端签名校验检测

* **行为序列与强迫交互**：
  1. 针对 ES 事件仅捕获连接动作而缺乏服务宿主程序路径的问题，防御工具（`mac-wheres-my-bootstrap`）利用 Bootstrap 端口向 `launchd` 查询指定域与服务名称背后的可执行路径。
  2. 获取宿主进程路径后，端侧检测引擎对连接请求方与服务提供方执行双端代码签名比对，重点筛查非苹果原生服务且跨 Team ID 的异常调用（如第三方未知进程接入可信特权更新助手），实现对 0day 级 XPC 滥用的行为捕获。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **安全 XPC 客户端校验模型**：完备的 XPC 服务端鉴权必须组合三维度检查，缺一不可：
  1. **代码签名约束**：核验 Apple 与开发者完整证书链（防伪造根证书）、限定 Bundle ID（防同厂商其他应用跨权调用）与 Team ID（防其他开发者应用滥用），并校验版本号防范降级攻击。
  2. **客户端运行环境核查**：验证连接端已开启 Hardened Runtime 与 Library Validation，避免受信任客户端先行遭受代码注入后再被借壳发包。
  3. **Audit Token 进程绑定**：严禁仅凭 PID 识别连接端，必须使用 Audit Token 抵御 PID 复用竞争条件攻击。
* **Bootstrap 服务路径解析与 ESF 检测架构**：
  1. **无 `jlaunchctl` 环境下的路径反查**：在早期工具失效后，防御侧借鉴 `launchctl` 内部机制，通过 `xpc_pipe_create_from_port` 与 `xpc_pipe_routine` 构造含 `type`（`system`/`user`/`login`/`pid`/`gui`）、`subsystem`、`handle`、`routine` 与 `name` 的 XPC 字典向 `launchd` 反查宿主程序路径。
  2. **跨厂商调用检测基线**：在 Endpoint Security 采集上下文中采用核心判别规则 `!service.is_apple && service.team_id != requestor.team_id` 识别潜在越权调用（非 AUTH 阻断态检测），同时指出系统底层仍亟需在 `es_event_xpc_connect_t` 中原生补充宿主程序路径与双端 Team ID 元数据。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mac, Where's My Bootstrap? - OBTS v7](https://objectivebythesea.org/v7/talks/OBTS_v7_fCsaba_bDalton.pdf)
