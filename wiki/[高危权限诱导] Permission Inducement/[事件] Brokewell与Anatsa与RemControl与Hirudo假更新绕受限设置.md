# [事件] Brokewell / Anatsa / RemControl / Hirudo 假更新与受限设置绕过

* **攻击类型**：高危权限诱导（多阶段安装器绕受限设置 + 假更新替换银行 App）
* **活跃时间与地区**：2024–2026 · 欧洲、北美及东南亚
* **涉事软件与样本**：已下载剖析 **3 份 Brokewell**（含希腊异形字 `'GοοgΙe Chrοme'` `jcwAz.EpLIq.vcAZiUGZpK`、`BNL`、`ID Austria`）与 **2 份 Anatsa**（`PDF Reader: Update`、`Android System`）；**RemControl**（本机 Keystore 现签证书 + 空洞 VPN 断网 Play Protect）；**Hirudo**（用打补丁副本直接替换 8 款印尼银行 App）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 伪装工具过审或假更新引流** | 以 PDF 阅读器、浏览器更新、短剧/购物或 IPTV（TVTap）诱导安装母体 Dropper；母体仅申领 `REQUEST_INSTALL_PACKAGES` 等极简权限降低杀软警惕 | **【伪装系统或应用更新】**<br>Brokewell 假更新遮罩原话：「Android is updating... Please dont turn off device.」<br>Vultur 恐吓原话：「Your system not safe, service McAfee Master Protection turned off. For using full device protection turn it on.」 |
| **2. 会话式安装器绕过 Android 13–15 受限设置** | 调用 `PackageInstaller.SessionParams` 分步会话释放二阶段加密载荷，天然绕过系统对侧载 APK 的无障碍灰色锁定；RemControl 先开空洞 VPN 断网 `com.android.vending` 屏蔽 Play Protect | — |
| **3. 权限劫持或直接替换正版银行 App** | 诱导开启无障碍并拦截设置/卸载/恢复出厂页面自动触发返回键；Hirudo 进一步以“应用内更新”诱导直接用植入 Hook 引擎的篡改版银行 App 替换正版，从内部致盲签名与无障碍检测 | — |







### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 静态逆向提取的高危权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `com.mehrafraz.sysupdate` | `81b414149ac1dc0e...` | 高危权限: `QUERY_ALL_PACKAGES`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20UnknownFamily_com.mehrafraz.sysupdate_81b41414.md) |
| `com.r9nkvx.qw2mpl` | `b2270c29b3d0a49a...` | 高危权限: `BIND_ACCESSIBILITY_SERVICE`, `CAMERA`, `FOREGROUND_SERVICE`, `READ_SMS`, `RECEIVE_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20UnknownFamily_com.r9nkvx.qw2mpl_b2270c29.md) |

### 汇聚信源与样本
* [ThreatFabric: Brokewell Banking Malware (2024-04-25)](https://www.threatfabric.com/blogs/brokewell-do-not-go-broke-by-new-banking-malware)
* [ThreatFabric: Hirudo From Fake Updates to Patched Banking Apps (2026-10-14)](https://www.threatfabric.com/blogs/hirudo-from-fake-updates-to-patched-banking-apps)
* [Group-IB: RemControl Android Banking Trojan (2026-09-23)](https://www.group-ib.com/blog/remcontrol-android-banking-trojan/)
* [NCC Group: Android Malware Vultur (2024-03-28)](https://www.nccgroup.com/research/android-malware-vultur-expands-its-wingspan/)
