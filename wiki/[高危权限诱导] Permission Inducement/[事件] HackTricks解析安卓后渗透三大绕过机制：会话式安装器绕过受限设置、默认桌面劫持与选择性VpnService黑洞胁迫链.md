# [事件] HackTricks 解析安卓后渗透三大绕过机制：会话式安装器绕过受限设置、默认桌面劫持与选择性 `VpnService` 黑洞胁迫链

- **追踪批次**：`Hop-171A`
- **涉及地区**：全球（Android 13+ 现代权限对抗方法论）
- **披露/更新时间**：2026-07-20
- **§0 准入自检**：满足 §0 准入要求：系统整合 HackTricks 披露的三大 Android 13+ 界面级高危诱导对抗技术——`PackageInstaller.createSession` 绕过受限设置、`ROLE_HOME` 默认桌面锁死安装流与选择性 `VpnService` 黑洞断网胁迫。

## 1. 机制与诱骗面综述

HackTricks《Android Malware 后渗透》指南系统拆解了 Android 13 引入受限设置（Restricted Settings）后，现代侧载木马与投放器（Dropper）用于突破系统防线并强迫用户完成授权的三大核心机制：一是利用会话式安装接口 `PackageInstaller.createSession/openSession` 模拟应用商店安装流程，使系统跳过对二阶段载荷的无障碍/通知监听灰显封锁；二是诱导获取 `ROLE_HOME` 默认桌面角色，令用户每次按 Home 键均被强拉回恶意 HTML 授权引导页；三是启用选择性 `VpnService` 黑洞，将恶意自身排除在隧道之外却截断其他应用流量，以断网胁迫用户完成全部权限授权。

## 2. 端侧四阶段交互链

1. 阶段 1（会话式安装器绕过受限设置）：Dropper 伪装为普通下载器，通过 `PackageInstaller.createSession` 安装二阶段载荷，令 Android 将子应用识别为商店安装来源，从而绕过“受限设置”对无障碍与通知监听开关的灰色禁用。
2. 阶段 2（`ROLE_HOME` 默认桌面锁死逃逸路径）：Dropper 注册 Home Intent 并诱导用户设为默认启动器（`ROLE_HOME`），用本地 HTML 承载后续分步引导，用户每次按主页键都会被强制拉回诱导流程。
3. 阶段 3（选择性 `VpnService` 黑洞制造断网胁迫）：Dropper 短暂申请合法 Android VPN 权限，将自身包名排除在隧道之外并接管默认 IPv4/IPv6 路由却丢弃转发包，使其他应用全部离线，逼迫用户返回完成未知来源与无障碍授权。
4. 阶段 4（授权落袋后自动撤除伪装）：待子载荷成功获得无障碍服务权限后，Dropper 主动放弃默认桌面角色并关闭黑洞 VPN，恢复设备表面正常状态以降低受害者警觉。

## 3. 核心要点提炼

- 受限设置的技术绕过分流指标：`PackageInstaller.createSession` 紧随跳转 `ACTION_ACCESSIBILITY_SETTINGS` 或 `ACTION_NOTIFICATION_LISTENER_SETTINGS` 是高置信度恶意 Dropper 信号。
- 默认桌面角色武器化：`ROLE_HOME` 不再仅用于流氓桌面驻留，而是作为安装授权阶段的“防退出牢笼”，得手即弃。
- 选择性 VPN 黑洞双重效用：既在心理上胁迫用户完成授权，又在网络层短暂阻断其他安全组件与云端风控上报。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：建立“低信誉应用调用 `PackageInstaller.createSession` 安装子包 + 申请 `ROLE_HOME` 或排除自身包名的本地 `VpnService` + 轮询无障碍开关状态”的三联检测图谱。
- **HSDR（高敏权限动态收敛）**：在无障碍授权校验中追溯会话式安装器的父包来源信誉（非官方应用商店签名的 Session 安装仍强制继承受限设置约束），并对异常零转发 `VpnService` 自动回收。
- **page-tagger**：识别 WebView 本地 HTML 承载的仿冒系统安装引导页及强迫设置默认桌面/VPN 的提示卡片。
- **3B Agent**：结合 `ROLE_HOME` 变更、本地 VPN 异常丢包率与频繁拉起无障碍设置页的上下文，即时阻断胁迫式安装链。

## 5. 一手验证来源

- [Android Malware 后渗透 - HackTricks](https://hacktricks.wiki/zh/generic-methodologies-and-resources/basic-forensic-methodology/android-malware-post-exploitation.html)
