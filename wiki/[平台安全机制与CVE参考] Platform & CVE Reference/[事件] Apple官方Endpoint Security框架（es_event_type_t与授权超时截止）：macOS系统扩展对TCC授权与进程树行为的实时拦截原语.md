# [事件] Apple官方Endpoint Security框架（es_event_type_t与授权超时截止）：macOS系统扩展对TCC授权与进程树行为的实时拦截原语

* **攻击类型**：高危权限诱导对抗基线 / macOS 系统扩展实时监控与同步阻断原语（基于 `Endpoint Security` C API 订阅 `es_event_type_t` 授权与通知事件，实时捕获并拦截假 DMG 安装器挂载、终端去隔离执行、TCC 权限修改与后台持久化注册行为）
* **活跃时间与地区**：涵盖 `macOS 10.15+` 及 `Mac Catalyst 13.0+` 平台安全框架生命周期 · 全球范围（信源为 Apple Developer 官方架构与事件类型规范文档，未披露单一案件发案数、感染量或涉案金额）
* **涉事软件与样本**：核心安全框架为 `Endpoint Security`（须由具备 `com.apple.developer.endpoint-security.client` entitlement 授权的 `System Extension` 承载，并打包于使用 `System Extensions` 框架安装和升级的宿主 App 中），涉及关键符号与原语包括 `es_event_type_t`（`ES_EVENT_TYPE_AUTH_*` 同步授权与 `ES_EVENT_TYPE_NOTIFY_*` 异步通知）、`es_message_t`、`es_event_tcc_modify_t`、`es_new_descendants_client(_:_:)`、`es_exec_entitlements(_:)`、`es_set_deadline_max_milliseconds` / `es_set_deadline_min_milliseconds`、`es_deadline_miss_mode_t` 与 `es_cs_validation_category_t`；对抗对象为仿冒软件 DMG/PKG 安装包、ClickFix 网页诱导粘贴执行的去隔离终端命令（如 `xattr -d com.apple.quarantine`）、`osascript` 假密码框及恶意 `LaunchAgent` 持久化载体（原文未披露具体恶意样本哈希或域名）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假安装包挂载与终端去隔离执行触发底层执行流拦截

* **行为序列与强迫交互**：
  1. 本条目综合 Apple Developer 官方《Endpoint Security》与《es_event_type_t》规范，并结合 `macOS` 端侧权限诱导对抗场景梳理，原文未披露具体实案受害者或特定欺诈文本。
  2. 在常见诱导链路中，攻击者通过仿冒软件官网诱导 `macOS` 用户下载未公证或临时签名（ad-hoc）的假 DMG/PKG 安装包，或利用 ClickFix 网页诱骗用户在终端粘贴执行去隔离命令（如 `xattr -d com.apple.quarantine`）。
  3. 端侧部署的 `Endpoint Security` 系统扩展通过 `es_subscribe(_:_:_:)` 订阅文件系统挂载、扩展属性变更及进程执行等事件（如 `ES_EVENT_TYPE_AUTH_MOUNT`、`ES_EVENT_TYPE_AUTH_DELETEEXTATTR`、`ES_EVENT_TYPE_AUTH_EXEC` 与 `ES_EVENT_TYPE_NOTIFY_FORK`），在恶意镜像挂载、隔离属性剥离及子进程拉起阶段即获取完整进程上下文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：假弹窗提权、TCC 权限修改与后台持久化行为遥测

* **行为序列与强迫交互**：
  1. 恶意加载器进入执行后，常借助 `osascript` 仿冒系统密码弹窗或拉起系统 TCC 引导提示，催促用户输入管理员密码并在隐私设置中放行辅助功能、屏幕录制或完全磁盘访问权限，同时向用户或系统目录写入后台启动项实现持久化。
  2. `Endpoint Security` 通过 `ES_EVENT_TYPE_NOTIFY_TCC_MODIFY` 事件（载荷结构体为 `es_event_tcc_modify_t`）向安全客户端实时推送 TCC 数据库的创建、修改与删除记录（`es_tcc_event_type_t`），并细粒度标明受影响主体标识类型（`Bundle ID`、可执行文件路径、`File Provider Domain ID` 或 `Policy ID`）、授予结果（允许、拒绝、受限等）以及变更原因（如用户提示回答 `ES_TCC_AUTHORIZATION_REASON_USER_SET`、系统偏好设置更改 `ES_TCC_AUTHORIZATION_REASON_SYSTEM_SET` 或 MDM 策略下发 `ES_TCC_AUTHORIZATION_REASON_MDM_POLICY`）。
  3. 配合后台启动项管理通知、进程任务端口访问授权（`ES_EVENT_TYPE_AUTH_GET_TASK`）、内存页保护变更（`ES_EVENT_TYPE_AUTH_MPROTECT`）以及代码签名运行时失效通知（`ES_EVENT_TYPE_NOTIFY_CS_INVALIDATED`），安全代理可将权限诱导与持久化行为纳入统一行为图谱。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：派生进程树精准作用域与同步授权超时截止（Deadline）控制

* **行为序列与强迫交互**：
  1. 为精准追踪可疑父进程派生出的恶意行为树并避免全局阻塞正常系统响应，`Endpoint Security` 提供了专门的作用域限定与超时截止管控接口。
  2. 客户端可调用 `es_new_descendants_client(_:_:)` 创建仅监控特定派生进程树的客户端实例，并利用 `es_exec_entitlements(_:)` 检查待执行映像的授权声明。
  3. 对于需要同步放行或拒绝的 `ES_EVENT_TYPE_AUTH_*` 事件，客户端可通过 `es_set_deadline_max_milliseconds` 与 `es_set_deadline_min_milliseconds` 严格设定毫秒级授权裁决窗口，并通过 `es_set_deadline_miss_mode` 配置超时处理策略——默认策略 `ES_DEADLINE_MISS_MODE_KILL` 会在超时未响应时终止客户端以保护系统可用性，亦可显式设为 `ES_DEADLINE_MISS_MODE_FAIL_CLOSED`（超时直接拒绝操作且不终止客户端）或 `ES_DEADLINE_MISS_MODE_FAIL_OPEN`（超时放行且不终止客户端）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：结合签名信誉与进程链在截止窗口内实施阻断

* **行为序列与强迫交互**：
  1. 端侧安全代理可依据 `Endpoint Security` 提供的代码签名验证类别（`es_cs_validation_category_t`）区分平台原生进程、App Store、Developer ID、企业签名与本地签名或无签名/无效签名进程（`ES_CS_VALIDATION_CATEGORY_LOCAL_SIGNING`、`NONE`、`INVALID`）。
  2. 当未公证或临时签名二进制触发敏感子进程执行、TCC 高危权限变更或后台项注册时，系统扩展可在设定的毫秒级截止窗口内结合父子进程链与上层界面话术研判直接下发 `AUTH` 拒绝裁决，从内核授权边界阻断恶意提权与持久化落盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **框架定位与部署要求（`Endpoint Security`）**：
  * **平台与语言**：C API 原语（`macOS 10.15+`、`Mac Catalyst 13.0+`），支持任意可进行原生调用的语言接入；须由宿主 App 通过 `System Extensions` 框架安装和升级，且系统扩展必须携带受控权限声明 `com.apple.developer.endpoint-security.client`。
* **关键管理函数与超时控制原语**：
  * 事件订阅管理：`es_subscribe(_:_:_:)`、`es_subscriptions(_:_:_:)`、`es_unsubscribe(_:_:_:)`、`es_unsubscribe_all(_:)`、`es_sync_client(_:_:)`。
  * 进程树作用域与权限检查：`es_new_descendants_client(_:_:)`（仅监控派生进程树）、`es_exec_entitlements(_:)`。
  * 授权裁决截止控制：`es_get_deadline_max_milliseconds` / `es_set_deadline_max_milliseconds`、`es_get_deadline_min_milliseconds` / `es_set_deadline_min_milliseconds`、`es_get_deadline_miss_mode` / `es_set_deadline_miss_mode`。
  * `es_deadline_miss_mode_t` 枚举值：`ES_DEADLINE_MISS_MODE_KILL`（默认，超时杀死客户端）、`ES_DEADLINE_MISS_MODE_FAIL_CLOSED`（超时拒绝操作但不杀客户端）、`ES_DEADLINE_MISS_MODE_FAIL_OPEN`（超时放行操作但不杀客户端）。
* **与权限诱导及进程对抗高度相关的 `es_event_type_t` 与结构体**：
  * **同步授权事件（`ES_EVENT_TYPE_AUTH_*`）**：`ES_EVENT_TYPE_AUTH_EXEC`（进程执行）、`ES_EVENT_TYPE_AUTH_MOUNT` / `AUTH_REMOUNT`（文件系统挂载）、`ES_EVENT_TYPE_AUTH_OPEN` / `AUTH_CREATE` / `AUTH_RENAME` / `AUTH_UNLINK`（文件操作）、`ES_EVENT_TYPE_AUTH_DELETEEXTATTR` / `AUTH_SETEXTATTR`（如扩展属性剥离/篡改）、`ES_EVENT_TYPE_AUTH_GET_TASK` / `AUTH_GET_TASK_READ`（获取任务控制/读端口）、`ES_EVENT_TYPE_AUTH_KEXTLOAD`（加载内核扩展）、`ES_EVENT_TYPE_AUTH_MPROTECT`（修改内存页保护）、`ES_EVENT_TYPE_AUTH_SIGNAL`（发送进程信号）、`ES_EVENT_TYPE_AUTH_UIPC_CONNECT` / `AUTH_XPC_CONNECT` / `AUTH_BOOTSTRAP_CHECK_IN` / `AUTH_BOOTSTRAP_LOOK_UP`（进程间通信与引导连接）。
  * **异步通知事件（`ES_EVENT_TYPE_NOTIFY_*`）**：`ES_EVENT_TYPE_NOTIFY_TCC_MODIFY`、`ES_EVENT_TYPE_NOTIFY_FORK`、`ES_EVENT_TYPE_NOTIFY_EXEC`、`ES_EVENT_TYPE_NOTIFY_EXIT`、`ES_EVENT_TYPE_NOTIFY_CS_INVALIDATED`（代码签名失效）、`ES_EVENT_TYPE_NOTIFY_REMOTE_THREAD_CREATE`（远程线程注入）、`ES_EVENT_TYPE_NOTIFY_TRACE`（调试附加）及进程 UID/GID 提权通知（`SETEUID` / `SETUID` / `SETREUID` 等）。
  * **TCC 变更结构与枚举**：`es_event_tcc_modify_t` 关联 `es_tcc_event_type_t`（`CREATE` / `DELETE` / `MODIFY`）、`es_tcc_identity_type_t`（`BUNDLE_ID` / `EXECUTABLE_PATH` / `FILE_PROVIDER_DOMAIN_ID` / `POLICY_ID`）、`es_tcc_authorization_right_t`（`ALLOWED` / `DENIED` / `LIMITED` / `ADD_MODIFY_ADDED` / `SESSION_PID` / `LEARN_MORE`）与 `es_tcc_authorization_reason_t`（`USER_SET`、`SYSTEM_SET`、`USER_CONSENT`、`MDM_POLICY`、`ENTITLED`、`SERVICE_POLICY`、`SERVICE_OVERRIDE_POLICY`、`APP_TYPE_POLICY`、`PROMPT_CANCEL`、`PROMPT_TIMEOUT`、`MISSING_USAGE_STRING` 等）。
  * **签名验证分类枚举（`es_cs_validation_category_t`）**：`PLATFORM`、`APP_STORE`、`DEVELOPER_ID`、`DEVELOPMENT`、`ENTERPRISE`、`TESTFLIGHT`、`ROSETTA`、`OOPJIT`、`LOCAL_SIGNING`、`NONE`、`INVALID`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Endpoint Security | Apple Developer Documentation](https://developer.apple.com/documentation/endpointsecurity)
  * [es_event_type_t | Apple Developer Documentation](https://developer.apple.com/documentation/endpointsecurity/es_event_type_t)
