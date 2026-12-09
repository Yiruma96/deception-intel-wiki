# [事件] Objective-See逆向macOS 26.4未公开Endpoint Security网络鉴权事件（ES_EVENT_TYPE_RESERVED_5与6）实现免Network Extension弹窗端侧拦截

* **攻击类型**：macOS 端侧恶意进程出站外联与免 Network Extension 授权弹窗拦截技术逆向（针对传统防火墙需引导用户审批 Network Extension 系统扩展交互门槛高的问题，逆向 macOS 26.4 未公开 Endpoint Security 网络连接 `AUTH`/`NOTIFY` 事件实现底层直接阻断）
* **活跃时间与地区**：2026-03-06（披露 macOS 26.3.1 EndpointSecurity 内核扩展越界 `es_subscribe` 触发内核恐慌问题已在 macOS 26.4 修复）至 2026-03-26（Patrick Wardle 于 Objective-See 发布《Building a Firewall ...via Endpoint Security!?》；Phorion 的 Luke 提供协作思路） · 全球 macOS 26.4+ 终端（对比覆盖 `MacOSX26.4.sdk` 与 `macOS 26.3`） · `ES_EVENT_TYPE_RESERVED_5` 强制要求端侧代理在 `15.000` 秒 `deadline` 内返回鉴权决策
* **涉事软件与样本**：系统组件涉及 `MacOSX26.4.sdk/usr/include/EndpointSecurity/ESTypes.h`、`/usr/sbin/mDNSResponder`（pid 434，uid 65，`is_platform_binary: 1`）、`/usr/bin/curl`（pid 3366，uid 501）、`com.apple.WebKit.Networking.xpc`（`/System/Volumes/Preboot/Cryptexes/Incoming/OS/System/Library/Frameworks/WebKit.framework/Versions/A/XPCServices/com.apple.WebKit.Networking.xpc/Contents/MacOS/com.apple.WebKit.Networking`）；授权声明涉及 `com.apple.developer.endpoint-security.client` 与 `content-filter-provider-systemextension`；验证集成对象为 Objective-See 开源防火墙 `LuLu`（`ESMonitor` 模块替代 `NEProvider`）与测试程序 `newESEvents`。原文未披露恶意样本 SHA-256 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：传统网络扩展交互门槛与 macOS 26.4 未公开 ES 事件引入

* **行为序列与强迫交互**：
  1. 在 macOS 传统端侧安全架构中，应用防火墙（如 `LuLu`）必须依赖 `Network Extension` 框架（配置 `content-filter-provider-systemextension` 权限）接管网络流；该机制不仅实现复杂，且部署时需频繁诱导或引导用户通过多层系统设置审批扩展加载，存在较高的交互部署门槛。
  2. 随着 `macOS 26.4` 与 `MacOSX26.4.sdk` 发布，Apple 在 `ESTypes.h` 的 `es_event_type_t` 枚举中首次新增了多枚未提供官方文档说明、仅命名为 `ES_EVENT_TYPE_RESERVED_*` 的保留事件——包括自 `macOS 26.3` 起声明的 `ES_EVENT_TYPE_RESERVED_0` 至 `_2`（事件号 `148`–`150`），以及自 `macOS 26.4.0` 起新增的 `ES_EVENT_TYPE_RESERVED_3` 至 `_6`（事件号 `151`–`154`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：订阅保留事件并捕获底层出站连接原始内存载荷

* **行为序列与强迫交互**：
  1. 研究者编写持有 `com.apple.developer.endpoint-security.client` 权限的测试客户端 `newESEvents`，调用 `es_new_client` 与 `es_subscribe` 依次尝试订阅 `ES_EVENT_TYPE_RESERVED_0` 至 `ES_EVENT_TYPE_RESERVED_6`。
  2. 实测结果显示，`RESERVED_0`–`_2`（类型 `148`–`150`）订阅失败（`result=1`），而 `RESERVED_3`–`_6`（类型 `151`–`154`）均订阅成功（`result=0`）。
  3. 当系统或终端进程发起网络活动时，回调立即连续收到成对事件：先是 `ES_EVENT_TYPE_RESERVED_5`（`type=153`，`ES_ACTION_TYPE_AUTH` 授权阻断型事件），紧接着是 `ES_EVENT_TYPE_RESERVED_6`（`type=154`，`ES_ACTION_TYPE_NOTIFY` 被动通知型事件）；早期交付进程多为负责全机 DNS 解析的 `/usr/sbin/mDNSResponder`（uid 65）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：原始指针解引用与反推 `es_event_reserved_network_t` 事件结构

* **行为序列与强迫交互**：
  1. 由于 SDK 头文件未公开结构体定义，研究者在回调中将 `&message->event` 首字段按指针解引用并按 16 字节对齐导出前 512 字节十六进制内容（经校验指针位于 `0x100000000` 与 `0x7fffffffffff` 之间）。
  2. 结合执行 `curl google.com`（目标解析 IP `142.250.73.110`，`AF_INET=2`）及 `mDNSResponder` 解析请求（如内部 `8.8.8.8` / `192.168.4.1` 与 XPC 解析路径 `com.apple.WebKit.Networking`）的字节比对，完整还原出 `es_event_reserved_network_t` 结构体布局。
  3. 逆向确认：`ES_EVENT_TYPE_RESERVED_5`（`153`）在出站网络连接真正建立**之前**触发，携带目标主机名或直连 IP、地址族及发起进程信息，并提供 `15` 秒响应期限以执行放行或拦截决策；`ES_EVENT_TYPE_RESERVED_6`（`154`）则在连接尝试完成后触发，额外附带解析后的 IP 地址以及当 `mDNSResponder` 作为 ES 归因进程时真正发起请求的 XPC 解析器路径（`resolver_path`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：接入 `LuLu` 实现零 Network Extension 端侧出站拦截及边界局限评估

* **行为序列与强迫交互**：
  1. 研究者在开源防火墙 `LuLu` 的系统扩展中验证了该机制：当检测到 `@available(macOS 26.4, *)` 时，直接跳过传统 `NEProvider` / Network Extension 初始化，改由自定义 `ESMonitor` 实例化 ES 客户端并订阅 `ES_EVENT_TYPE_RESERVED_5`，在 `handleESMessage:client:` 中提取负责进程与远端端点信息并复用 `LuLu` 现有规则匹配与拦截体系。
  2. 同时原文客观指出四项工程边界：其一，Endpoint Security 不支持检查数据包载荷内容或执行流量代理；其二，该事件目前仍属 Apple 未公开接口，仅适用于 `macOS 26.4`，暂未向生产版 `LuLu` 正式发布；其三，`ES_EVENT_TYPE_RESERVED_5` 的 `AUTH` 响应硬期限仅有 `15` 秒（超时将导致 ES 客户端被系统终止，对需要等待人工交互确认的桌面防火墙而言过短，而 Network Extension 可无限期挂起连接等待用户点击）；其四，使用 Endpoint Security 仍需 Apple 官方审批授予 `com.apple.developer.endpoint-security.client` 权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`MacOSX26.4.sdk/usr/include/EndpointSecurity/ESTypes.h` 新增保留枚举与 `newESEvents` 订阅实测输出**：
  ```c
  // The following events are available beginning in macOS 26.3
      ES_EVENT_TYPE_RESERVED_0,
      ES_EVENT_TYPE_RESERVED_1,
      ES_EVENT_TYPE_RESERVED_2,

  // The following events are available beginning in macOS 26.4.0
      ES_EVENT_TYPE_RESERVED_3,
      ES_EVENT_TYPE_RESERVED_4,
      ES_EVENT_TYPE_RESERVED_5,
      ES_EVENT_TYPE_RESERVED_6,
  ```
  ```text
  # ./newESEvents
  RESERVED_0 (type=148): failed (result=1)
  RESERVED_1 (type=149): failed (result=1)
  RESERVED_2 (type=150): failed (result=1)
  RESERVED_3 (type=151): subscribed (result=0)
  RESERVED_4 (type=152): subscribed (result=0)
  RESERVED_5 (type=153): subscribed (result=0)
  RESERVED_6 (type=154): subscribed (result=0)
  ```
* **逆向还原的 `es_event_reserved_network_t` 未公开结构体定义与 `curl google.com` 实测事件输出**：
  ```c
  typedef struct {
      uint32_t  address_family;   // 0x00 — AF_INET=2, AF_INET6=30
      uint8_t   padding1[20];     // 0x04
      uint32_t  address_family2;  // 0x18
      uint8_t   resolved_ip[4];   // 0x1c — resolved IP address
      uint8_t   padding2[24];     // 0x20
      uint32_t  hostname_len;     // 0x40 — length of hostname
      uint8_t   padding3[8];      // 0x44 — ptr to something at 0x48
      char      hostname[256];    // 0x50 — null terminated hostname
      // NOTIFY only:
      char      resolver_path[];  // 0xe5+ — XPC resolver path
  } es_event_reserved_network_t;
  ```
  ```text
  [*] event type: 153
      action_type: AUTH
      version: 10
      deadline: 260587420990 (15.000 seconds remaining)
      process pid: 3366
      process path: /usr/bin/curl
      process uid: 501
      is platform binary: 1
      hostname: google.com
      resolved: 142.250.73.110
      af: IPv4

  [*] event type: 154
      action_type: NOTIFY
      version: 10
      process pid: 3366
      process path: /usr/bin/curl
      ...
      resolver: /System/Volumes/Preboot/Cryptexes/Incoming/OS/System/Library/Frameworks/WebKit.framework/Versions/A/XPCServices/com.apple.WebKit.Networking.xpc/Contents/MacOS/com.apple.WebKit.Networking
  ```
* **`LuLu` 集成 `ES_EVENT_TYPE_RESERVED_5` 核心代码片段**：
  ```objc
  if(@available(macOS 26.4, *)) {
      os_log_debug(logHandle, "macOS 26.4+ detected, using ES network events");
      ESMonitor* esMonitor = [[ESMonitor alloc] init];
      [esMonitor start];
      // skip NEProvider / sysext entirely
  }
  ```
  ```objc
  es_new_client(&_esClient, ^(es_client_t* client, const es_message_t* msg) {
      [self handleESMessage:msg client:client];
  });

  es_event_type_t events[] = { ES_EVENT_TYPE_RESERVED_5 };
  es_subscribe(_esClient, events, 1);
  ```
* **附带已修复内核态 Bug 说明**：在 `macOS 26.3.1` 中，若特权 ES 客户端调用 `es_subscribe` 传入大于等于 `ES_EVENT_TYPE_LAST` 的越界事件编号，会触发 `EndpointSecurity` 内核扩展越界读取并引发系统级 `panic`（已于 `macOS 26.4` 修复）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Building a Firewall ...via Endpoint Security!? - Objective-See's Blog](https://objective-see.org/blog/blog_0x86.html)
