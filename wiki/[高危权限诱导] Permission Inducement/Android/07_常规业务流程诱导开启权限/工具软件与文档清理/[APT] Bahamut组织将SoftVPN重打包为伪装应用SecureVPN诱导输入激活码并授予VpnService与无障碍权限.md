# [APT] Bahamut组织将SoftVPN重打包为伪装应用SecureVPN诱导输入激活码并授予VpnService与无障碍权限

* **攻击类型**：高危权限诱导 · 仿冒网站侧载分发、激活码门控反沙箱、VpnService 与 Android 无障碍服务（AccessibilityService）协同窃密
* **活跃时间与地区**：自 2022 年 1 月起活跃（仿冒域名 `thesecurevpn[.]com` 注册于 2022 年 1 月 27 日，首份样本于 2022 年 3 月 17 日由新加坡 IP 上传至 VirusTotal 并触发 ESET YARA 规则，C2 服务器 `ft8hua063okwfdcu21pw[.]de` 首次观测于 2022 年 3 月 20 日，ESET 于 2022 年 11 月 23 日公开披露）。主要面向中东与南亚地区的特定实体与个人开展定向鱼叉式钓鱼攻击；攻击高度定向，ESET 遥测数据中未见大规模泛化感染实例。定量指标：共识别出至少 **8 个连续迭代版本**（`secureVPN_104.apk` 至 `secureVPN_1010b.apk`），对应 2 个合法宿主应用分支及 10 个已披露样本哈希。
* **涉事软件与样本**：
  * **归因组织与恶意家族**：雇佣黑客/网络间谍 APT 组织 **Bahamut**；恶意家族 **Bahamut Spyware**（ESET 检出名 `Android/Spy.Bahamut.M`）。
  * **仿冒品牌与重打包宿主应用**：
    * 伪装应用名称：**SecureVPN**（仅提供 Android 安装包，与合法跨平台服务 `securevpn.com` 无任何关联）。
    * 分支一（`secureVPN_104` 至 `secureVPN_108`）：植入合法应用 **SoftVPN**（包名 `com.secure.vpn`）。
    * 分支二（`secureVPN_109`、`SecureVPN_1010`、`secureVPN_1010b`）：植入开源合法应用 **OpenVPN**（包名 `com.openvpn.secure`，源码中 `VERSION_NAME` 硬编码为 `1.0.0`）。
  * **分发域名与 C2**：
    * 仿冒分发网站：`thesecurevpn[.]com`（`172.67.185[.]54`，从未上架 Google Play）。
    * C2 服务器：`ft8hua063okwfdcu21pw[.]de`（`104.21.10[.]79`，HTTPS 通信）。
  * **高危权限与窃取范围**：VPN 隧道权限（`VpnService`）、无障碍服务（`AccessibilityService`）、开机自启（`BOOT_COMPLETED`）、通讯录、短信（SMS）、通话记录、设备位置、通话录音、外部存储文件列表、已安装应用列表、设备账户、设备信息（网络连接类型、IMEI、IP、SIM 卡序列号）；借无障碍键盘记录窃取 **SafeNotes** 笔记以及 **imo-International Calls & Chat、Facebook Messenger、Viber、Signal Private Messenger、WhatsApp、Telegram、WeChat、Conion** 的聊天消息与通话信息。
  * **样本哈希（SHA-1）**：
    * `2E40F7FD49FA8538879F90A85300247FBF2F8F67`（`com.secure.vpn`，SoftVPN 重打包版）
    * `1A9371B8AEAD5BA7D309AEBE4BFFB86B23E38229`（`com.secure.vpn`，SoftVPN 重打包版）
    * `976CC12B71805F4E8E49DCA232E95E00432C1778`（`com.secure.vpn`，SoftVPN 重打包版）
    * `B54FFF5A7F0A279040A4499D5AABCE41EA1840FB`（`com.secure.vpn`，SoftVPN 重打包版）
    * `C74B006BADBB3844843609DD5811AB2CEF16D63B`（`com.secure.vpn`，SoftVPN 重打包版）
    * `3144B187EDF4309263FF0BCFD02C6542704145B1`（`com.openvpn.secure`，OpenVPN 重打包版）
    * `2FBDC11613A065AFBBF36A66E8F17C0D802F8347`（`com.openvpn.secure`，OpenVPN 重打包版）
    * `4F05482E93825E6A40AF3DFE45F6226A044D8635`（`com.openvpn.secure`，OpenVPN 重打包版）
    * `79BD0BDFDC3645531C6285C3EB7C24CD0D6B0FAF`（`com.openvpn.secure`，OpenVPN 重打包版）
    * `7C49C8A34D1D032606A5E9CDDEBB33AAC86CE4A6`（`com.openvpn.secure`，OpenVPN 重打包版）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒网站搭设与定向激活码投递

* **行为序列与强迫交互**：
  1. Bahamut 组织基于免费网页模板搭建高仿服务网站 `thesecurevpn[.]com`，借用合法品牌名称“SecureVPN”，但页面文案与视觉风格与官方站点 `securevpn.com` 完全无关，仅提供 Android APK 直接下载。
  2. 攻击者通过鱼叉式钓鱼等定向渠道（报告指出具体初始投递渠道未知，可能为邮件、社交媒体、即时通讯或短信）将仿冒网站链接与**专属激活码（activation key）**一并发送给精心筛选的目标个人，仿冒网站页面本身不公开提供激活码。
* **真实诱骗原话 / 界面文案**：

> **【仿冒网站首页文案（`thesecurevpn.com`）】**
> * `"Want anything to be easy with SecureVPN."`（想用 SecureVPN 让一切变得轻松吗。）
> * `"Provide a network for all your needs with ease and fun using SecureVPN discover interesting features from us.Most people make the mistake of forcing themselves to network.Or they pretend to be outgoing to make new connections."`（使用 SecureVPN 轻松有趣地满足您的一切网络需求，发现我们的特色功能。大多数人都会犯下强迫自己去联网的错误，或者假装外向去建立新连接。）
> * `"Download"`（红色下载按钮）

#### 阶段 2：绕过安全警告侧载安装重打包 APK

* **行为序列与强迫交互**：
  1. 受害者在手机浏览器中访问 `thesecurevpn[.]com` 并点击红色 `Download` 按钮，浏览器下载恶意安装包（如 `secureVPN_1010b.apk`）。
  2. 面对 Chrome 浏览器弹出的潜在危害文件提示，受害者点击 `OK` 确认保留并完成侧载安装。
  3. 攻击者在早期版本（`secureVPN_104`～`108`）中将恶意代码植入 SoftVPN，后期因原版 SoftVPN 停止维护导致无法正常建立 VPN 连接，为防止目标因“VPN 不可用”而卸载应用，攻击者从 `secureVPN_109` 起改用开源的 OpenVPN 作为宿主应用重打包，确保受害者能获得真实可用的 VPN 体验。
* **真实诱骗原话 / 界面文案**：

> **【浏览器侧载确认弹窗】**
> * `"This type of file can harm your device. Do you want to keep secureVPN_1010b.apk anyway?"`（此类型的文件可能会损害您的设备。您仍要保留 secureVPN_1010b.apk 吗？按钮：`"Cancel"` / `"OK"`）

![阶段 2 实景（报告原图）：仿冒 SecureVPN 下载落地页（thesecurevpn.com）及点击下载后触发的 Chrome 浏览器 APK 侧载确认弹窗（secureVPN_1010b.apk）](../../../../assets/report_screenshots/p1_perm/www-welivesecurity-com-fcd181a6a2_2fd69008.png)

#### 阶段 3：激活码门控校验与诱导开启 VpnService / 无障碍权限

* **行为序列与强迫交互**：
  1. 启动应用后，叠加在合法 VPN 代码层之上的 Bahamut 恶意模块首先弹出**激活码输入界面**，拦截并门控全部后续功能。用户输入攻击者提前发放的激活码后，客户端向 C2 服务器 `ft8hua063okwfdcu21pw[.]de` 发起 HTTPS 校验；仅当校验通过并返回通信令牌（token）后，合法 VPN 功能与后台间谍模块才会同时解锁启用。若激活码错误或未输入，VPN 与间谍行为均不触发（藉此规避动态分析沙箱）。
  2. 激活成功后，应用正常触发 VPN 连接流程，诱导用户授予系统 `VpnService` 网络连接权限以建立真实加密隧道。
  3. 随后，应用向用户展示引导请求，诱导其手动进入系统设置开启**无障碍服务（Accessibility services）**权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（首屏激活码门控与权限引导）】**
> * 应用启动后即要求用户输入有效激活码（activation key），才允许启用 VPN 及后续功能；随后弹出请求引导用户手动开启 Android 无障碍服务（Accessibility services）。

#### 阶段 4：本地数据库暂存与跨应用无障碍持续窃密

* **行为序列与强迫交互**：
  1. 获得权限后，Bahamut 间谍代码通过 `BOOT_COMPLETED` 广播实现开机自启，并利用内容观察者（Observers）实时监听短信、通讯录与通话状态变化。
  2. 恶意代码滥用已开启的无障碍服务实施全天候键盘记录与界面内容抓取，专门针对 **SafeNotes** 笔记应用以及 **imo、Facebook Messenger、Viber、Signal Private Messenger、WhatsApp、Telegram、WeChat、Conion** 等 8 款通讯应用的聊天内容与通话记录。
  3. 与多数移动端间谍软件直接实时回传不同，该样本将窃取的通讯录、短信、通话记录、录音、定位、外存文件清单及无障碍记录先统一写入本地数据库暂存，再经 HTTPS 加密通道批量上传至 `ft8hua063okwfdcu21pw[.]de`，并支持接收 C2 下发的新版应用更新链接。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双分支重打包与源码标识残留**：在反编译代码的版本信息中，`secureVPN_104` 至 `secureVPN_108` 分支的 `PARENT_APPLICATION_ID` 指向 SoftVPN 原包名 `com.secure.vpn`；`secureVPN_109` 至 `secureVPN_1010b` 分支的 `PARENT_APPLICATION_ID` 指向 OpenVPN 原包名 `com.openvpn.secure`，且多个版本之间 `VERSION_NAME` 均硬编码为 `1.0.0` 未随版本号后缀变化。恶意代码实现在合法 VPN 代码层之上。
* **激活码执行护栏（Execution Guardrails）**：启动阶段的激活码校验逻辑独立于原版 OpenVPN 功能，由 Bahamut 自研并直接与 `ft8hua063okwfdcu21pw[.]de` 交互。未获取有效激活码与服务端返回 token 时，载荷与 VPN 均保持休眠，导致自动化动态分析沙箱难以判定其恶意性（类似护栏手法亦见于 Bahamut 此前在 `SecureChat` 中要求创建并登录账户、以及 APT-C-23 要求输入 Coupon Code 的模式）。
* **历史同源结构**：仿冒 SecureVPN 样本中的恶意包类名及本地数据库 SQL 查询语句，与 Cyble 和 CoreSec360 此前披露的 Bahamut `SecureChat` 行动高度一致。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bahamut cybermercenary group targets Android users with fake VPN apps - ESET Research](https://www.welivesecurity.com/2022/11/23/bahamut-cybermercenary-group-targets-android-users-fake-vpn-apps)
