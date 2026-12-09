# [APT] GravityRAT 伪装 BingeChat 加密聊天应用诱授权限窃取通讯备份案

* **攻击类型**：高危权限诱导 · 伪装开源即时通讯应用的定向侧载间谍软件（Android 存储、通话记录、短信与 WhatsApp 备份窃取）
* **活跃时间与地区**：2021 年 11 月起（Chatico 域名首次出现）至 2022 年 6 月（ESET 遥测在印度捕获 1 例 Chatico 受害者）、2022 年 8 月（BingeChat 域名注册）至 2023 年 6 月（BingeChat 行动仍处于活跃状态） · 重点针对印度及南亚地区定向目标
* **涉事软件与样本**：
  * **攻击组织**：SpaceCobra（ESET 内部追踪代号，针对印度的 GravityRAT 长期运营者）
  * **伪装应用与包名**：`BingeChat`（包名 `eu.siacs.bingechat`，基于开源 OMEMO Instant Messenger / Conversations 二次打包；ESET 检出名 `Android/Spy.Gravity.A`）、`Chatico`（包名 `eu.siacs.chatico`）
  * **样本哈希（SHA-1）**：`2B448233E6C9C4594E385E799CEA9EE8C06923BD`（BingeChat）、`25715A41250D4B9933E3599881CE020DE7FA6DC3`（BingeChat）、`1E03CD512CD75DE896E034289CB2F5A529E4D344`（Chatico）
  * **分发网站与下载路径**：`bingechat[.]net`（172.67.203[.]168，2022-08-18 注册，HTTrack 克隆自 Colorlib 模板）、`https://downloads.bingechat[.]net/uploadA/c1d8bad13c5359c97cab280f7b561389153/BingeChat.zip`、`chatico.co[.]uk`（104.21.41[.]147，2021-11-19 首次发现，已下线）；均未上架 Google Play 商店
  * **C2 基础设施**：`dev.androidadbserver[.]com` / `ping.androidadbserver[.]com`（172.67.196[.]90）、`cld.androidadbserver[.]com` / `adb.androidadbserver[.]com`（104.21.12[.]211）、`jre.jdklibraries[.]com`（75.2.37[.]224）、`dev.jdklibraries[.]com`（104.21.24[.]109）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向投放与注册制下载门控

* **行为序列与强迫交互**：
  1. 攻击者使用 HTTrack 工具于 2022 年 7 月 5 日复制 Colorlib 合法网页模板，并于 2022 年 8 月 18 日注册 `bingechat[.]net` 架设伪装聊天软件官网。
  2. 与广撒网钓鱼不同，该站点关闭了公开账号注册通道，仅在攻击者预期特定目标（可能校验 IP、地理位置、定制 URL 或特定时间窗口）访问时开放凭据或下载权限，以此筛选高价值定向目标。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 网站向访问者将 `BingeChat` 宣传为一款免费的即时通讯与文件共享服务，并要求访客先登录账号后才提供安装包下载。

#### 阶段 2：诱导点击官网下载并侧载安装 APK

* **行为序列与强迫交互**：
  1. 目标用户访问 `https://www.bingechat[.]net` 后，看到主打「全能应用（The app for everything）」的宣传落地页，诱导点击白色的 `DOWNLOAD APP` 按钮。
  2. 受害者通过特定下载链接（如 `downloads.bingechat[.]net/.../BingeChat.zip`）获取并侧载安装未上架 Google Play 的 `BingeChat`（或早期的 `Chatico`）APK。
* **真实诱骗原话 / 界面文案**：

> **【恶意分发官网页面实景文案】**
> * `"The app for everything"`（“全能应用”）
> * `"BingeChat has been referred to as “the app for everything.” Its many features go far beyond simple chat capabilities."`（“BingeChat 被誉为‘全能应用’，其丰富功能远不止基础聊天。”）
> * `"DOWNLOAD APP"`（下载按钮文案）

![阶段 2 实景（报告原图）：BingeChat 恶意分发官网首页及 DOWNLOAD APP 诱导下载界面](../../../../assets/report_screenshots/p1_perm/www-welivesecurity-com-aab87e176c_f2c5e845.png)

#### 阶段 3：借合法聊天界面掩护诱导授予全套敏感权限

* **行为序列与强迫交互**：
  1. 应用安装后提供基于开源 OMEMO Instant Messenger（Conversations 重构版）的真实账号创建与登录界面，外观与正常加密通讯工具无异。
  2. 在应用首次启动、用户尚未完成账号注册或登录之前，应用即集中弹出系统权限申请框，以保障聊天及文件共享功能正常运作为由，诱导用户允许读取外部存储、通讯录、短信、位置以及明显超出常规聊天所需的**通话记录读取权限**。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * ESET 报告指出，应用在启动后向用户请求授予“正常运行所需的全部必要权限”；除通话记录权限外，其余权限均符合常见即时通讯应用的常规认知，从而降低受害者警觉。

#### 阶段 4：未登录即静默窃取 WhatsApp 加密备份并支持远程删档

* **行为序列与强迫交互**：
  1. 在用户尚未登录聊天账号时，内置的 GravityRAT 模块已率先向硬编码 C2 `https://dev.androidadbserver[.]com` 注册受感染设备，并获取备用节点（`cld.androidadbserver[.]com` 与 `ping.androidadbserver[.]com`）。
  2. 恶意代码采集设备基本信息、地理位置、IMEI/IMSI、SIM 卡序列号、通话记录、通讯录与短信，并将待外传数据暂存于外部存储 `/storage/emulated/0/Android/ebc/` 及 `/storage/emulated/0/bc/` 下的多个 `.log` 文件中。
  3. 重点扫描外置存储中包括 WhatsApp 加密数据库备份（`.crypt12`、`.crypt13`、`.crypt14`、`.crypt18`、`.crypt32`）及各类文档/音视频文件（`jpg`、`pdf`、`doc`/`docx`、`xls`/`xlsx`、`ppt`/`pptx`、`opus` 等），通过 HTTPS 上传至 C2 后清理本地暂存文件。
  4. 新版增加了 C2 双向指令执行能力，可按指令远程抹除设备上的特定扩展名文件、全部通讯录或全部通话记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **白包复用与代码沿袭**：`BingeChat`（`eu.siacs.bingechat`）与 `Chatico`（`eu.siacs.chatico`）均保留开源 `OMEMO IM`（包名沿用 `eu.siacs.*` 前缀）的正常聊天代码，同时植入与 2021 年 `SoSafe Chat` 案高度同源的 GravityRAT 恶意类结构。
* **事件触发与持久化**：清单文件注册 `BOOT_COMPLETED` 开机自启及多项系统状态广播接收器（包括 `USER_UNLOCKED`、`USB_DEVICE_ATTACHED`、`CONNECTIVITY_CHANGE`、`ACTION_POWER_CONNECTED`/`DISCONNECTED`、`TIME_TICK` 等），确保在无用户登录交互下持续唤醒采集。
* **数据暂存路径与远程销毁指令**：
  * 本地暂存路径：`/storage/emulated/0/Android/ebc/oww.log`、`obb.log`，以及 `/storage/emulated/0/bc/ms.log`、`cl.log`、`cdcl.log`、`cdms.log`、`cs.log`、`location.log`。
  * 新增 C2 指令：`DeleteAllFiles`（按扩展名删除已窃取目标文件）、`DeleteAllContacts`（清空通讯录）、`DeleteAllCallLogs`（清空通话记录）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: Android GravityRAT Goes After WhatsApp Backups](https://www.welivesecurity.com/2023/06/15/android-gravityrat-goes-after-whatsapp-backups)
