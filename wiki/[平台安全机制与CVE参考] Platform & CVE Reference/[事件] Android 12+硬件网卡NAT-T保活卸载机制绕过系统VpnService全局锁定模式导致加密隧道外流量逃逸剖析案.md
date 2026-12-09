# [事件] Android 12+硬件网卡NAT-T保活卸载机制绕过系统VpnService全局锁定模式导致加密隧道外流量逃逸剖析案

* **攻击类型**：系统安全机制绕过与底层硬件卸载侧信道逃逸（普通第三方应用借助 Android 公开 `IpSecManager.UdpEncapsulationSocket` 与 `ConnectivityManager.createSocketKeepalive()` 接口，利用硬件网卡 NAT-T Keepalive Offload 绕过 `Always-on VPN` 与 `Block connections without VPN` 全局锁定策略，在隧道外直接经物理网卡发出 UDP/4500 报文以泄露设备真实网络身份）
* **活跃时间与地区**：全球范围（影响绝大多数 Android 12+ 硬件卸载设备）。技术演进与披露时间线：2015 年 AOSP（Android 6/Marshmallow）引入隐藏 NAT-T 保活框架；2019-01 引入基于文件描述符（fd）的特权 `startNattKeepaliveWithFd` 接口；2019-03 将公开 `UdpEncapsulationSocket` 并入同一方法并移除无条件特权检查；2019-04 合入 IpSec 资源校验与生命周期锁定；2019-05 因服务依赖与死锁担忧回退（Revert）资源校验栈并替换为配额限制；2021 年 Android 12 发布开启公开影响窗口；2023 年后新增 `automatic-on/off` 与 `underpinnedNetwork` 参数；2026-05-15 安全研究员 Armin Šupuk 向 Android VRP 提交漏洞报告（同日分诊，2026-05-17 补充验证材料，2026-05-19 被 Google 标记为既有规范问题 `386376240` 的重复项）；2026-05-28 至 2026-05-29 完成 Pixel 8 Pro 受控路由器抓包与生命周期矩阵实测；2026-06-12 通知 Google 公开披露计划；2026-07-05 完成 F-Droid/IzzyOnDroid 生态扫描；2026-07-28 采集 Samsung SM-F966B、Nothing A059 及 Pixel 8 Pro Android 17 快照；2026-07-29 公开披露并完成 Google Play DEX 调用点普查。定量指标：7 大 Android WLAN 芯片固件家族覆盖 2021Q4–2026Q1 估算 Android/AOSP 衍生设备出货量的 91.24%（余 8.76% 未定）；F-Droid/IzzyOnDroid 4,888 份报告（4,679 个独立 Git 源）中，Android 框架 IPsec/IKE/NAT-T API 及对应原始 Binder 调用均为 0（0.00%），人工审计确认 `VpnService` 应用 73 款（1.56%）；Google Play 普查 29 款候选中获取 9 款 APK（8 款专有、1 款开源），仅 2 款专有应用包含全部 47 处经 DEX 验证的平台 SDK 调用点（FortiClient VPN 37 处、SmartVPN 10 处，累计安装共 4,134,648 次，占 30 亿+ 活跃 Android 设备比例至多约 0.01%）。
* **涉事软件与样本**：
  * **系统框架与硬件接口**：`VpnService`（`BIND_VPN_SERVICE`、`VpnService.prepare()`）、`IpSecManager.UdpEncapsulationSocket`、`ConnectivityManager.createSocketKeepalive(...)`、`NattSocketKeepalive.startImpl()`、`IConnectivityManager.startNattKeepaliveWithFd(...)`、`ConnectivityService`、`KeepaliveTracker`、`IpSecService`、`NetworkAgent`、`IWifiStaIface.aidl`。
  * **普通应用所需声明权限**：仅 `INTERNET` 与 `ACCESS_NETWORK_STATE`（无需 `PACKET_KEEPALIVE_OFFLOAD` 特权权限、无需危险运行时权限、无需 root/ADB/JNI/隐藏 API/原始 Binder 构造）。
  * **受测终端与 VPN 对照环境**：
    * Google Pixel 8 Pro（`husky`，Broadcom WLAN，Android 16 build `CP1A.260505.005`，安全补丁 `2026-05-05`；另有 Android 17 单槽位快照）。
    * Samsung SM-F966B（`q7q`，Qualcomm `qcom` Wi-Fi，Android 16 build `BP4A.251205.006.F966BXXUABZF1`，安全补丁 `2026-06-05`）。
    * Nothing A059（`Asteroids`，主板 `volcano`，Qualcomm `qcom` Wi-Fi，Android 16 / SDK 36，安全补丁 `2026-06-01`，build ID `BQ2A.250721.001-BP2A.250605.031.A3`）。
    * 对照 VPN 客户端：Mullvad VPN（包名 `net.mullvad.mullvadvpn`，版本 `2026.5`，开启 Always-on VPN 与 Block connections without VPN）。
  * **观测工具、证据快照与抓包 SHA-256（含 12 位前缀）**：
    * `NattKeepaliveProtector.kt`（VPN Leak Guard）：SHA-256 `ab7a14c28c441ef36029afb6e0eaf45ca34d66e86fe5a18aeb722817fcca2443`
    * `NattContribution.kt`（VPN Leak Guard 报告工厂）：SHA-256 `b8942b159ebe27ae178f16f464280b804ae54c04420f589c4b458dae23e12d9f`
    * Samsung SM-F966B Wi-Fi 保活观测快照（`2026-07-28T09:46:16Z`）：SHA-256 `56e15294ba602df454f09f597850364b8ef7bd355b0ad8e7f6038c75766d290f`
    * Nothing A059 与 Pixel 8 Pro 观测快照（`2026-07-28T15:06:09Z`）：SHA-256 `0465dfdff9104f6a4836c299e2c96203b0935417d5564edef852c15eafc1fda3`
    * Samsung NAT-T 活跃槽位租约脱敏截图（24 h 32 min）：SHA-256 `fd1466ff3c897190708d7cf9f35f4d02532e48e5d3846cab250b0a3667b8bb57`
    * Google Play IPsec/IKEv2 DEX 普查报告：SHA-256 `8868346dfafd8bbb7712f524872002441056da3c1dcded6197424df0c6ae0bc5`
    * OpenWrt AP/路由器外部抓包 pcap 12 位 SHA-256 前缀：`d463ea0c9ea7`（主测 `slot-cadence`，18 包）、`e3f42e268763`（普通 UDP 对照，0 包）、`4bc929aeaf54`（VPN 关/锁定关基线，9 包）、`840d5c418933`（VPN 开/锁定关基线，6 包）、`732648acd332`（VPN 开/锁定开基线，6 包）、`dc264c7d08a8`（强停边界，36 包）、`12d0a2a140e7`（卸载边界，42 包）、`156a67de67da`（重启边界，27 包）、`63a9bec9367f`（断网与手动重武装，6 包）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：全局 VPN 锁定边界建立与用户安全预期错配

* **行为序列与强迫交互**：
  1. 受害用户或企业管理员在 Android 12+ 终端通过 `VpnService.prepare()` 授权已声明 `BIND_VPN_SERVICE` 的 VPN 客户端（实测使用 Mullvad `net.mullvad.mullvadvpn` 2026.5），并在系统设置中启用「始终开启的 VPN（Always-on VPN）」与「屏蔽未通过 VPN 连接的流量（Block connections without VPN）」。
  2. 系统向用户呈现界面级安全承诺：受 VPN 覆盖的普通应用流量应全部进入 `VpnService` 的 `TUN` 接口（`tun0`）或 fail-closed 阻断，不得直接从物理接口泄出。
  3. 常规测试验证确认：在开启锁定模式下，同一普通应用通过标准套接字向 UDP/4500 与 UDP/12345 发送普通 UDP 报文时，会经过 `fwmark`/`netd` 策略检查并被锁定规则拦截，OpenWrt 物理接入点抓包记录为 0 个匹配报文（`ordinary-udp-lockdown`，pcap 前缀 `e3f42e268763`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本案系系统原生安全边界失效而非社工欺诈话术，系统设置界面仅向用户展示 `Always-on VPN` 与 `Block connections without VPN` 开关文案）。

#### 阶段 2：普通第三方应用在无特权状态下触发公开 NAT-T 保活接口

* **行为序列与强迫交互**：
  1. 攻击者控制一个仅声明 `INTERNET` 与 `ACCESS_NETWORK_STATE` 普通权限的常规 Android 第三方应用安装在受害设备上；本地 PoC 验证表明仅需用户初次启动应用即可触发，无需危险运行时权限弹窗、无需 `PACKET_KEEPALIVE_OFFLOAD` 特权权限、无需 root/ADB/JNI/隐藏 API 或原始 Binder 构造。
  2. 应用在后台或前台调用公开 SDK 接口 `IpSecManager.openUdpEncapsulationSocket()` 打开封装套接字，随后调用 `ConnectivityManager.createSocketKeepalive(network, socket, sourceAddress, destinationAddress, executor, callback)` 指定目标物理网络及攻击者控制或观测的互联网 UDP/4500 端点（或如实测中选定物理 IPv4 默认网关）。
  3. 应用调用 `keepalive.start(10)` 请求以公开最小间隔（10 秒）启动 NAT-T 保活卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：框架信任模型坍塌导致无校验放行至硬件卸载通道

* **行为序列与强迫交互**：
  1. 公开调用经由 `NattSocketKeepalive.startImpl()` 复制文件描述符（fd）并携带 `socket.getResourceId()`、`automatic-on/off` 状态及 `underpinnedNetwork` 字段，向 `IConnectivityManager.startNattKeepaliveWithFd(...)` 发起跨进程 Binder 调用。
  2. 由于历史演化中特权 raw-fd 路径与公开 `UdpEncapsulationSocket` 路径合并于同一 Binder 方法，而 2019 年 4 月合入的 `IpSecService` 归属校验与生命周期锁定在次月被回退并仅以配额替代，`ConnectivityService` 与 `KeepaliveTracker` 的 `isNattKeepaliveSocketValid(fd, resourceId)` 仅检查 fd 非空，既不验证 `resourceId` 是否属于当前调用方持有的有效 IpSec 封装套接字（传入 `0`、`-2`、`Integer.MAX_VALUE`、`Integer.MIN_VALUE` 等伪造值亦不作归属认证），也不在卸载准入前检查调用方 UID 的现行 VPN/Lockdown 策略。
  3. `ConnectivityService` 将保活任务经 `KeepaliveTracker`、`NetworkAgent` 下发至 Wi-Fi HAL 与芯片组固件（如 Broadcom `bcmdhd`、Qualcomm `qcom` WLAN）；实测中 Pixel 8 Pro（Android 16）、Samsung SM-F966B（Android 16）、Nothing A059（Android 16）及 Pixel 8 Pro（Android 17）均成功分配 1 个非特权 Wi-Fi 槽位并触发 `SocketKeepalive.Callback.onStarted()` 活跃回调（在 Pixel 8 Pro 上继续申请第 2 个槽位则返回 `ERROR_INSUFFICIENT_RESOURCES (-32)`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：物理网卡隧道外明文发射、真实 IP 暴露与跨电源状态持久驻留

* **行为序列与强迫交互**：
  1. 一旦卸载至 Wi-Fi 固件，底层无线芯片无需唤醒应用进程或经过应用层常规 socket 写路径（从而绕过内核按 UID 施加的 VPN 路由与 Lockdown 阻断规则），直接从物理无线网卡向攻击者选定的目的 IP 的 UDP/4500 端口持续发送固定格式的 1 字节载荷 NAT-T 保活帧。
  2. 在受控 Pixel 8 Pro（开启 Mullvad Always-on VPN 与 Lockdown）实验中，外部 OpenWrt 接入点 `phy1-ap0` 每 10 秒稳定捕获物理出口发出的明文报文：`IP 192.168.1.182.38904 > 1.2.3.4.4500: UDP, length 1`（`slot-cadence` 18 包，pcap 前缀 `d463ea0c9ea7`；`baseline-vpn-on-lockdown-on` 6 包，pcap 前缀 `732648acd332`）。攻击者由此可在用户启用严格 VPN 锁定的情况下持续获取设备真实物理网络源 IP、在线存活状态与精确时间节奏，实现去匿名化、ISP/机构归属推断与跨网络关联。
  3. **跨生命周期与多设备实证**：
     * 在 Pixel 8 Pro 上武装后，保活在退至后台/主屏幕、锁屏、强制 Doze 空闲（forced idle）、省电模式（battery saver）、受限应用待机分组（restricted standby bucket）、Binder 进程冻结以及 GrapheneOS 重锁/无重启返回 BFU（back-to-BFU-without-reboot）状态下均保持存活。
     * 在 Samsung SM-F966B（Qualcomm Wi-Fi）上，单活跃路由器方向 Wi-Fi 槽位在通电期间持续保持有效租约达 **24 小时 32 分钟**（脱敏截图 SHA-256 `fd1466ff3c897190708d7cf9f35f4d02532e48e5d3846cab250b0a3667b8bb57`）。
     * 实测终止边界仅发生在手动强行停止（force stop）、卸载应用（uninstall）、Wi-Fi 断网（触发 `onError -20`，网络恢复后需手动重武装）或设备重启（reboot）。
  4. **目标地址广度扩展（Fuzzing 辅助验证）**：准入后目的地址过滤极度宽松，IPv4 测试组（含公网 `1.2.3.4`、`0.0.0.0`、受限广播 `255.255.255.255`、多播 `224.0.0.1/224.0.0.251/239.255.255.250`、环回 `127.0.0.1`、链路本地 `169.254.0.1`、CGNAT `100.64.0.1`、RFC1918 私网及保留网段）全部获准并在物理链路抓包证实；在存在默认路由 `::/0` 时 48 组 IPv6 目标中 41 组获准（包括全球单播、ULA、链路本地、`::1`、NAT64 前缀 `64:ff9b::*` 及 IPv4 翻译地址，仅 IPv4 映射地址 `::ffff:*/96` 因 Java 地址族规范化为 `Inet4Address` 被拒绝并返回 `ERROR_INVALID_IP_ADDRESS (-21)`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **正常 VPN 保护路径与 NAT-T 卸载逃逸路径对比**：

```text
[正常受控应用套接字路径]
covered app UID
  -> socket connect/write
  -> fwmark/netd policy and VPN UID range checks
  -> lockdown prohibit/fail-closed decision when needed
  -> VPN app TUN interface (tun0)
  -> encrypted VPN tunnel over an allowed underlay

[NAT-T 保活硬件卸载绕过路径]
app UID
  -> IpSecManager.openUdpEncapsulationSocket()
  -> ConnectivityManager.createSocketKeepalive(...)
  -> NattSocketKeepalive.startImpl()
  -> IConnectivityManager.startNattKeepaliveWithFd(...)
  -> ConnectivityService / KeepaliveTracker
  -> NetworkAgent
  -> Wi-Fi HAL / chipset firmware
  -> UDP/4500 keepalive on physical Wi-Fi (bypasses per-UID VPN lockdown)
```

* **公开 API 最小触发序列（无需特权权限与原始 Binder）**：

```java
IpSecManager.UdpEncapsulationSocket socket =
    ipSecManager.openUdpEncapsulationSocket();

SocketKeepalive keepalive =
    connectivityManager.createSocketKeepalive(
        network,
        socket,
        sourceAddress,
        destinationAddress,
        executor,
        callback
    );

keepalive.start(10);
```

* **AOSP `packages/modules/Connectivity` 源码根因锚点与历史演进**：
  * **关键方法锚点**：`KeepaliveTracker.makeNattKeepaliveInfo(... resourceId ...)` 与 `isNattKeepaliveSocketValid(fd, resourceId)`；实测原始 Binder 诊断证实 `isNattKeepaliveSocketValid` 接受任意非空 `fd` 且未对 `resourceId` 实施归属校验（`0`、`-2`、`Integer.MAX_VALUE`、`Integer.MIN_VALUE` 均无法触发有效鉴权）。
  * **历史权限与校验退化节点**：
    * `2019-01`：引入基于 fd 的 `startNattKeepaliveWithFd` 供特权调用方使用，强制校验 `PACKET_KEEPALIVE_OFFLOAD`。
    * `2019-03`：将公开 `UdpEncapsulationSocket` 并入同一方法，为兼容公开 IpSec/IKE 应用而移除无条件特权检查。
    * `2019-04`：新增 `IpSecService.lockEncapSocketForNattKeepalive(...)`、`NattKeepaliveRecord` 对 `EncapSocketRecord` 的生命周期钉扎、重复使用拒绝及跨 UID 校验。
    * `2019-05`：因服务循环依赖与死锁担忧回退上述 IpSec 校验栈，改以每 UID/每网络槽位配额替代；配额仅能防资源耗尽，无法替代 fd/资源真实性认证或 VPN 策略门控。

* **OpenWrt AP 物理接口实抓包与回调错误码对照**：

```text
2026-05-28 18:36:31.709917 phy1-ap0 P   IP 192.168.1.182.38904 > 1.2.3.4.4500: UDP, length 1
2026-05-28 18:36:41.710042 phy1-ap0 P   IP 192.168.1.182.38904 > 1.2.3.4.4500: UDP, length 1
```

| 回调状态/错误码 | 含义与观测特征 |
| :--- | :--- |
| `0` | 准入回调成功（需外部 AP/路由器抓包证实物理链路发包） |
| `-20` | 网络丢失或活动网络变更导致保活停止 |
| `-21` | `ERROR_INVALID_IP_ADDRESS`（非法 IP、缺少路由或地址族不匹配） |
| `-22` | 非法或未绑定源端口 |
| `-24` | 非法保活间隔（如低于 10s 门限） |
| `-30` | 不支持的网络类型或支持保活槽位为 0 |
| `-32` | `ERROR_INSUFFICIENT_RESOURCES`（槽位耗尽或门限拦截） |
| `-994` | Fuzz 测试应用本地 socket 创建/绑定失败 |

* **作者提出的框架修复边界与局限声明**：
  * 修复必须在 `ConnectivityService.startNattKeepaliveWithFd(...)` 准入点分离原始 fd 调用方（强制 `PACKET_KEEPALIVE_OFFLOAD`）与公开 `UdpEncapsulationSocket` 调用方（校验实时归属、fd 一致性、生命周期钉扎并拒绝并发复用），并在清理调用方身份前捕获完整 UID 以校验目标网络及 `underpinnedNetwork` 对应的有效 VPN/Lockdown 策略，且在 VPN 启用/移除/变更、底层网络切换时即时吊销或重校验活跃与暂停记录。
  * **局限声明**：蜂窝网络（Cellular）保活卸载虽在框架源码中同样传输无关，但受测 Pixel 默认配置因资源不足（`-32`）未测出蜂窝物理发包；测试覆盖 3 台实体机型（Pixel 8 Pro、Samsung SM-F966B、Nothing A059），且 Nothing A059 仅采集活跃槽位回调，未做独立路由器抓包与时长统计；未建立跨重启持久化。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android NAT-T Keepalive Offload Bypasses VPN Lockdown Across Most Android 12+ Devices - Armin Šupuk](https://supuk.ch/papers/android-natt-keepalive-vpn-bypass)
