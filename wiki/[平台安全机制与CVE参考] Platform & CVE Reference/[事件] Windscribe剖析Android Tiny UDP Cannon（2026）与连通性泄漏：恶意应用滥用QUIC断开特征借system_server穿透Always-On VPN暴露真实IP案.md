# [事件] Windscribe剖析Android Tiny UDP Cannon（2026）与连通性泄漏：恶意应用滥用QUIC断开特征借system_server穿透Always-On VPN暴露真实IP案

* **攻击类型**：Android 特权系统进程旁路与 VPN 隧道绕过（本地恶意应用滥用 QUIC 连接拆除机制诱使 `system_server` 外发流量、系统级连通性检查豁免）
* **活跃时间与地区**：2022 年（连通性检查泄漏首次披露）至 2026 年 11 月（Windscribe 系统剖析 2026 年 Android 16 `Tiny UDP Cannon` 缺陷；Google 于 2026 年中将其结案为 `Won't Fix (Infeasible)`） · 全球 Android 用户（iOS 不受此特定缺陷影响，高敏匿踪需求群体如记者、活动人士等风险最高）
* **涉事软件与样本**：涉事系统机制为 Android `Always-On VPN`、锁定模式（`Block connections without VPN` / Lockdown Mode）及 Android 16 特权进程 `system_server` 关联的 QUIC 连接拆除（teardown）逻辑；无单一特定在野包名或样本哈希，触发前提为设备本地已安装恶意应用；GrapheneOS 已在系统层修复该漏洞，原生 Android 仅可通过临时 ADB 配置项（`connectivity_keep_alive_on_disconnect`）缓解。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高隐私需求用户开启 VPN 锁定防线却被诱装恶意应用

* **行为序列与强迫交互**：
  1. 受害者在 Android 网络设置中同时启用 `Always-On VPN`（开机常驻连接）与 `Block connections without VPN`（锁定模式），预期设备所有出站网络流量均被强制封锁在 VPN 隧道内。
  2. 攻击者通过第三方渠道或社工手段诱骗受害者下载并运行恶意应用——单纯访问恶意网页或接入恶意公共 Wi-Fi 无法独立触发 2026 年的 `Tiny UDP Cannon` 漏洞，恶意应用必须已在本地驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：本地恶意应用免额外特权滥用 QUIC 连接拆除机制

* **行为序列与强迫交互**：
  1. 驻留本地的恶意应用无需请求额外网络特权或破坏第三方 VPN 客户端，而是定向滥用 Android 16 内置的 QUIC 连接拆除（connection-teardown）功能。
  2. 与之对照，自 2022 年起持续存在的 Wi-Fi 连通性检查泄漏无需任何恶意应用：设备每当自动连接新 Wi-Fi 时，系统为了探测公共网络认证页（captive portal），会在 VPN 隧道外直接外发真实源 IP、DNS 与 HTTPS 探测流量。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：借特权进程 `system_server` 路由豁免穿透 Always-On VPN

* **行为序列与强迫交互**：
  1. Android 锁定模式的核心控制边界在于按应用 UID 过滤普通应用流量，但操作系统默认对其自身核心特权进程与底层连接操作实施路由豁免。
  2. 恶意应用借 QUIC 连接拆除机制诱使特权后台进程 `system_server` 代其绕过 VPN 隧道边界，直接经底层物理 Wi-Fi 接口向外发送特制 UDP 载荷；由于所有移动端 VPN 均受限于同一套系统框架，更换其他 VPN 应用亦无法阻断该旁路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：真实源 IP 暴露与高敏目标去匿名化追踪

* **行为序列与强迫交互**：
  1. 远端攻击者收到绕过隧道直出的特制数据包，直接获知受害者设备的真实源 IP 地址；常规浏览器 IP 自检工具因仅观察浏览器应用层连接，无法发觉此类底层系统旁路泄漏。
  2. 对于普通消费者该旁路主要暴露基础网络接入指纹，但对依赖高度匿名的记者、举报人等高风险用户，攻击者可据此将真实 IP 与接入时间、网络位置交叉关联以还原物理行踪。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **UID 过滤边界与系统豁免机制**：Android 锁定模式在设计上仅拦截普通应用 UID 的隧道外流量，而非拦截整机全部流量；系统底层连通性任务及 `system_server` 代发行为在路由优先级上高于 VPN 框架，使移动端 VPN 无法实现桌面平台内核级防火墙式的默认拒绝（fail-closed）隔离。
* **历史演进与处置分歧**：Windscribe 梳理了 Android VPN 泄漏的结构性演进——2022 年 Wi-Fi 连通性检查泄漏被 Google 认定为「按设计工作」（`Working as intended`）并保持未改；2024 年出现浏览器直接系统调用及切换重连期间的 DNS 泄漏；2026 年 `Tiny UDP Cannon` 被 Google 漏洞奖励计划以 `Won't Fix (Infeasible)` 结案（称仅影响已安装恶意应用的设备），仅 GrapheneOS 等加固系统完成系统层修补，常规设备仅能借助 ADB 临时禁用 `connectivity_keep_alive_on_disconnect`（大版本系统更新或恢复出厂设置后会失效）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android VPN Leaks Dissected: 2022 Connectivity Checks vs. 2026 Tiny UDP Cannon QUIC Teardown Bypassing Always-On VPN - Windscribe](https://windscribe.com/blog/android-vpn-leaks)
