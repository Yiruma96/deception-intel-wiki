# [事件] Android Enterprise网络活动日志（DnsEvent与ConnectEvent）：TCP与DNS取证追踪木马C2与直连IP与UDP绕过盲区

* **攻击类型**：高危权限诱导 · 恶意软件利用 `DnsEvent`/`ConnectEvent` 记录盲区（直连固定 IP、自定义 DNS/UDP 通信）规避取证，及流氓 DPC 非法开启网络监控提示暴露风险
* **活跃时间与地区**：2026-12 · 全球 · 适用于 Android 8.0（API level 26）及以上 Device Owner 全设备与 Android 12（API level 31）及以上工作资料 Profile Owner 及 `DELEGATION_NETWORK_LOGGING` 委托应用（每批日志上限 1200 条事件；`ID` 字段需 Android 9.0 / API level 28+）；原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：机制规范映射高阶 Android 银行木马、间谍软件以及非法托管设备后开启网络活动监控的流氓 DPC；涉及系统日志与取证接口：`DevicePolicyManager.setNetworkLoggingEnabled()`、`isNetworkLoggingEnabled()`、`retrieveNetworkLogs()`、`DeviceAdminReceiver.onNetworkLogsAvailable()`、`DELEGATION_NETWORK_LOGGING`、`setAffiliationIds()`、`onUserAdded()`、`DISALLOW_ADD_USER`、`DISALLOW_ADD_PRIVATE_PROFILE`、`DnsEvent`（含 `Hostname`、`Inet addresses`、`Address count`、`Package name`、`Timestamp`、`ID`）、`ConnectEvent`（含 `Inet addresses`、`Port`、`Package name`、`Timestamp`、`ID`）；未披露在野恶意样本包名、开发者、签名证书或 SHA-256 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网络活动日志启用与权限边界（企业取证与流氓 DPC 监控启停）

* **行为序列与强迫交互**：
  1. 在合规取证场景中，企业安全团队在 Android 8.0+（Device Owner）或 Android 12+（Profile Owner 与 `DELEGATION_NETWORK_LOGGING` 委托应用）上调用 `DevicePolicyManager.setNetworkLoggingEnabled(..., true)` 开启原生网络活动日志，用于追踪钓鱼落地页解析与木马 C2 回连并精确关联发起请求的应用包名（Profile Owner 开启时仅记录工作资料活动，不包含个人资料流量）。
  2. 在非法托管场景中，流氓 DPC 亦可借助受管身份开启网络日志监控设备流量；但系统设定了严格的防静默跨越约束：若设备中存在任何未通过 `setAffiliationIds()` 关联的次级用户或配置文件（如访客用户、应用分身 clone profiles 或私密空间 private space profiles 等无法关联的主体），系统将立即暂停全设备网络日志并在调用 `retrieveNetworkLogs()` 时抛出 `SecurityException`，同时阻塞缓冲区并在移除未关联配置前清空已缓存日志（全托管设备默认拦截托管/分身/私密空间，管理员可通过 `DISALLOW_ADD_USER` 或 `DISALLOW_ADD_PRIVATE_PROFILE` 禁用访客/次级用户）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术。

#### 阶段 2：系统监控警示暴露（快捷设置与通知栏强制透明度提示）

* **行为序列与强迫交互**：
  1. 只要网络活动日志处于激活状态，Android 系统就会强制向设备用户揭示流量正在被监控的事实，成为识别流氓 DPC 非法管控的关键暴露信号。
  2. 系统在两处界面固定展示监控状态提示：第一，用户点击快捷设置（Quick Settings）中的受管设备信息标签时，`Device management` 对话框内会呈现说明 DPC 正在监控网络流量的专项段落；第二，当用户初次面临网络日志监控时，通知栏会弹出一条可关闭的系统通知（如「设备正在监控网络流量」/「组织正在监控网络流量」），点击该通知即可查看包含网络监控说明的 `Device monitoring` 对话框（当 DPC 调用 `setNetworkLoggingEnabled(..., false)` 关闭日志时，该通知随即消失并删除未上报日志）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术。

#### 阶段 3：高阶木马规避系统网络库（直连 IP、自定义 DNS 与 UDP/QUIC 盲区绕过）

* **行为序列与强迫交互**：
  1. 根据 Android Enterprise 官方《Network activity logging》规范明确披露，端侧 `DnsEvent` 与 `ConnectEvent` 仅捕获应用调用 Android 内置系统网络库（或底层调用系统网络库的常见第三方库）发起的活动，存在两类关键对抗盲区。
  2. **DNS 解析盲区**：`DnsEvent` 仅记录系统网络请求中将主机名解析为 IP 地址的查询（`Address count` 为 0 表示未解析成功），不会记录名称服务器发现等辅助 DNS 查询；攻击者编写的高阶银行木马与间谍软件可通过以下三种方式完全避开 `DnsEvent` 捕获：直接与 DNS 名称服务器通信、调用 Java DNS 库自行解析（或自建 DoH 通道）、或跳过 DNS 查询直接连接硬编码固定 IP 地址。
  3. **连接传输盲区**：`ConnectEvent` 仅记录成功和失败的 TCP 连接，**完全不记录 UDP 传输**；同时，若恶意应用绕过标准网络库直接发出系统调用（system calls）进行主机直连，同样不会被记录。高阶木马因此偏好使用基于 UDP 的 QUIC 协议或底层系统调用直连硬编码 C2，从而使原生网络活动日志失效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术。

#### 阶段 4：批次拉取与网络层遥测补齐边界

* **行为序列与强迫交互**：
  1. 由于日志不支持随机单条查询，DPC 的 `DeviceAdminReceiver` 子类需在收到 `onNetworkLogsAvailable()` 回调后立即凭 `batchToken` 调用 `retrieveNetworkLogs()` 提取按时间顺序排列的日志批次（每批最多 1200 条事件；Android 9.0+ 起附带从开启日志或重启后单调递增的 `ID` 字段以排查缺口），若处理延迟导致缓冲区覆盖或管理员中途停用日志，调用将返回 `null`。
  2. 鉴于端侧系统网络日志无法覆盖直连 IP、直接系统调用与 UDP/QUIC 通道，官方明确指出需配合企业 VPN 网关或防火墙等网络层遥测进行绝对流量监控，并以端侧日志提供的包名归因能力作为互补。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术。

---

### 真实样本静态逆向与代码对抗特征

依据 Android Enterprise 官方《Network activity logging》文档披露，日志提取回调、`DnsEvent`/`ConnectEvent` 字段结构及调试强制触发命令如下：

1. **DPC 批次提取与 `DnsEvent` 域名过滤核心代码（Kotlin）**：
```kotlin
fun onNetworkLogsAvailable(
    context: Context,
    intent: Intent,
    batchToken: Long,
    networkLogsCount: Int
) {
    val dpm = getManager(context)
    var logs: List<NetworkEvent>? = null
    // Fetch the batch of logs with the batch token from the callback's arguments.
    try {
        logs = dpm.retrieveNetworkLogs(getWho(context), batchToken)
    } catch (e: SecurityException) {
        // Perhaps an unaffiliated user - handle the exception ...
    }

    // Here, logs might be null if the token doesn't match or logging was deactivated.
    logs?.forEach {
        // Requires API level 28+ for getId()
        if (it is DnsEvent) {
            reportDnsHostToServer(it.hostname, it.getTimestamp(), it.getId())
        }
    }
}
```

2. **`DnsEvent` 与 `ConnectEvent` 关键取证字段结构**：
   * `DnsEvent`：`Hostname`（如 `host.example.com`）、`Inet addresses`（如 `203.0.113.9, 198.51.100.25`）、`Address count`、`Package name`（如 `com.android.chrome`）、`Timestamp`、`ID`（API 28+）。
   * `ConnectEvent`：`Inet addresses`（如 `2001:db8::2f:abc:0`）、`Port`（TCP 端口号，如 `80`）、`Package name`、`Timestamp`、`ID`（API 28+）。

3. **开发调试强制触发日志回调（Android 9.0 / API 28+）**：
```bash
adb shell dpm force-network-logs
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Network activity logging | Android Enterprise](https://developer.android.com/work/dpc/logging)
