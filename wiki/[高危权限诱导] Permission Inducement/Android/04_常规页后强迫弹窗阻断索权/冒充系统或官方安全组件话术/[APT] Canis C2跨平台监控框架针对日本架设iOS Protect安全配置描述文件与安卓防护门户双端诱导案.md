# [APT] Canis C2跨平台监控框架针对日本架设iOS Protect安全配置描述文件与安卓防护门户双端诱导案

* **攻击类型**：高危权限诱导（配置描述文件安装诱导与 Android 无障碍服务强迫授权）、短信钓鱼（Smishing）与中间人凭证劫持（AiTM Phishing），涉及覆盖 Android、iOS、Windows、Linux、macOS 五大平台的定向监控框架。
* **活跃时间与地区**：关联伪装域名于 2026 年 1 月初起陆续注册，框架内硬编码活动标识 `CANIS_2026_FEB` 及载荷 `2025/12〜2026/2/10合計支払明細書` 显示筹备与早期投递活动可追溯至 2025 年底至 2026 年 2 月；2026 年 3 月 6 日注册 `info-payeasy[.]com`，3 月 19 日研究机构从社交平台获知样本，3 月 21 日攻击者加固暴露接口并切换 `americanexpress-site[.]com`，2026 年 4 月 8 日 Hunt.io 发布完整披露 · 日本（基础设施托管于日本千叶县印西市 Oracle 云机房 AS31898，C2 测试日志亦指向日本神奈川县设备） · `/api/c2/commands` 日志暴露期间记录 2 个唯一设备 ID（其中 1 个疑似攻击者测试自用终端）；仿冒电子账单索要金额 `¥173,769`；`/api/payloads` 暴露 17 项跨平台载荷与日语诱饵。
* **涉事软件与样本**：
  * 恶意框架与活动代号：`Canis C2`（源自代码内硬编码活动标识 `CANIS_2026_FEB`；后台管理标题为 `CANIS C2 超高度端末識別`）
  * 恶意安卓包与伪装应用：`PayEasy-Viewer.apk`（SHA-256：`564b381dc3e6fc737fd9b46fb5ee1e06f4e333d2886f0805514af44947a4c271`）；安装后呈现为名为 `Device Shield` 的手机安全与存储优化工具，内含无障碍服务类 `com.deviceshield.service`
  * 伪装品牌与钓鱼域名（全部经 `Name[.]com` 注册及解析）：
    * 活跃钓鱼站（指向 `161.33.154[.]144`，3 月 6 日签发 Let's Encrypt 证书 SHA-256：`F8E9A720468C89F191D8CB12D46D81EF67B87A9EF95A307835C556A0885BD181`）：`info-payeasy[.]com`（域名仿冒日本缴费平台 Pay-Easy，页面主体仿冒日本先买后付服务 `あと払いペイディ` / Paidy）
    * 二次切换钓鱼站（3 月 21 日切换 Cloudflare 代理与新 TLS 证书，指向 `161.33.154[.]144`）：`americanexpress-site[.]com`（仿冒美国运通日语信用卡登录页）
    * 关联双端安全伪装域名（早期停放于 `34.111.179[.]208`）：`ios-inc[.]app`、`applesecurity[.]pro`（历史爬取均返回标题 `iOS Protect - セキュリティ構成プロファイル`）、`android-protect[.]com`、`devicesecurity[.]pro`、`ios-deviceprotect[.]com`、`iosdevicepolicy[.]app`
  * C2 基础设施：`161.33.154[.]144`（开放端口 22/OpenSSH_8.7、80/443 nginx/1.20.1、5000 登录面板 `Security Research Dashboard` 默认用户名 `admin`、5432 PostgreSQL；Canis C2 Python 服务端默认监听 8080 端口并由 nginx 反向代理，搭配 SQLite 存储受害指纹）
  * 高危权限与能力：Android 无障碍服务（`com.deviceshield.service`，用于输入注入、屏幕捕获、键盘记录与 GUI 输入抓取）、前台服务持久化（`android.app.IActivityManager.setServiceForeground`）、电池优化豁免、GPS 连续定位、相机拍照与视频流窃取、麦克风录音、动态凭证覆盖层注入（`Phishing_overlay`）及 ServiceWorker 任意代码执行；iOS 配置描述文件诱导与零点击漏洞（评估 `BlastDoor`、媒体管道隔离与 `ImageIO` 沙箱）；桌面端 Windows PowerShell AD 域枚举及 Linux Systemd `sysupdate` 持久化服务。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多品牌高仿域名部署与账单/安全门户引流

* **行为序列与强迫交互**：
  1. 攻击者自 2026 年 1 月初起通过 `Name[.]com` 集中注册 `ios-inc[.]app`、`applesecurity[.]pro`、`android-protect[.]com`、`devicesecurity[.]pro`、`ios-deviceprotect[.]com`、`iosdevicepolicy[.]app` 等模仿苹果与安卓官方系统防护风格的日语域名，其中 `ios-inc[.]app` 与 `applesecurity[.]pro` 曾部署标题为 `iOS Protect - セキュリティ構成プロファイル`（iOS Protect - 安全配置描述文件）的伪装测试页面。
  2. 2026 年 3 月 6 日，攻击者注册 `info-payeasy[.]com` 并部署至日本 Oracle 云主机 `161.33.154[.]144`；通过移动端浏览器场景（疑似短信钓鱼 Smishing）诱导日本目标访问 `info-payeasy[.]com/pages/overview.html`。
  3. 该页面混用了两大日本支付品牌增强可信度：域名仿冒用于线上/ATM 缴税与购物的 `Pay-Easy`，而网页正文则完整仿冒先买后付服务 `あと払いペイディ`（Paidy），展示虚构客户编号（`58021-394599981411-3948`）、2026 年 3 月份高达 `¥173,769` 且将于 `2026年3月31日` 到期的“后付费结算/月度会员”电子账单，并将下方的账单明细全部模糊隐藏，强制要求通过“安装应用并授权”才能解除模糊查看明细（页面右下角还挂载了基于 ElevenAgents 的日语客服聊天挂件）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Paidy 电子账单钓鱼页文案（页面实景）】**
> * `"あと払いペイディ"`（后付 Paidy）
> * `"電子請求書"`（电子账单）
> * `"お客様番号 58021-394599981411-3948"`（客户编号 58021-394599981411-3948）
> * `"ご請求月 2026年3月分 / お支払い期限 2026年3月31日 / ご利用サービス 後払い決済 / 月額会員 / ご請求金額 ¥173,769"`（账单月份 2026年3月 / 付款期限 2026年3月31日 / 使用服务 后付费结算·月度会员 / 账单金额 ¥173,769）
> * `"明細の詳細はセキュリティ認証が必要です"`（查看账单明细需要安全认证）
> * `"アプリをインストールし、権限を許可してください"`（请安装应用并授予权限）
> * `"お困りですか？ / チャットを開始する"`（遇到困难了吗？/ 开始聊天——右下角仿客服聊天挂件）
>
> **【iOS / Android 伪装更新门户及 C2 诱饵载荷名称】**
> * `"iOS Protect - セキュリティ構成プロファイル"`（iOS Protect - 安全配置描述文件——部署于 `ios-inc[.]app` 与 `applesecurity[.]pro`）
> * `"Android専用アップデート"`（Android 专用更新——`/api/payloads` Payload #3）
> * `"2025/12〜2026/2/10合計支払明細書"`（2025/12 至 2026/2/10 合计支付明细书——`/api/payloads` Payload #16）
> * `"International Dog Photo Awards 2026"`（2026 国际狗狗摄影大赛——`FingerprintPage.generate_html()` 根路径伪装封面页）

![阶段 1 实景（报告原图）：info-payeasy.com 域名测绘档案，显示其于 2026-03-06 经 Name.com 注册并解析至 161.33.154.144](../../../../assets/report_screenshots/p1_perm/hunt-io-f8af4f92d2_37d6c9b8.png)

![阶段 1 实景（报告原图）：info-payeasy.com/pages/overview.html 仿冒 Paidy 电子账单页，以 ¥173,769 账单与模糊明细强制诱导下载应用并授权](../../../../assets/report_screenshots/p1_perm/hunt-io-f8af4f92d2_5a171dde.png)

#### 阶段 2：浏览器端静默硬件指纹测绘与投递可行性校验

* **行为序列与强迫交互**：
  1. 在引导安装恶意包或配置描述文件之前，Canis C2 根路径由 `FingerprintPage.generate_html()` 生成名为 `International Dog Photo Awards 2026` 的伪装封面页，诱使访客上传照片，并在界面上显示带日语提示语的模拟上传进度条直至显示完成。
  2. 在受害者误以为正在上传照片期间，网页后台并发执行 10 个 JavaScript 指纹采集函数，读取本地 IP、电池状态、传感器读数、时区、网络特征，并逐项校验 `webdriver` 属性以识别和过滤自动化分析沙箱。
  3. 脚本同时调用 Canvas 2D API 渲染特定字体文本（`"CANIS"`、`"FP"` 及设备 ID 后 6 位）、圆弧、矩形与阴影，利用不同移动终端 GPU 驱动的像素渲染微差计算滚动 `djb2` 哈希生成唯一设备指纹，并通过 `/api/agent/register` 上报服务端。
  4. 服务端 Payload #15 中的 `ComprehensiveDeliveryValidator` 类接收指纹并结合 `ThreatIntelligenceFeed` 校验，针对 iOS、Android、Windows、macOS 评估 7 种投递手段的可行性、成功概率、检测风险及绕过前提（例如对 iOS 设备检查 `BlastDoor`、媒体管道隔离与 `ImageIO` 沙箱状态以决定采用安全配置描述文件诱骗抑或基于 `ForcedEntry` 思路的零点击投递）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 伪装封面页以 `"International Dog Photo Awards 2026"` 赛事投稿名义提供照片上传入口，并在前端顺序显示日语进度条提示文本直至展示“完成”状态，借此掩护后台浏览器与 Canvas 2D 硬件指纹采集执行。

#### 阶段 3：端内强迫交互（Device Shield 全面扫描）与高危权限授予

* **行为序列与强迫交互**：
  1. 在 Android 端，受害者为查看被模糊隐藏的电费/月结账单明细，按照网页提示下载并侧载安装 `PayEasy-Viewer.apk`（内部应用名 `Device Shield`）。
  2. 打开应用后，界面将自身伪装为系统安全与存储优化工具，阻断受害者返回账单页的操作流程，提示用户必须先启动手机安全扫描并授予全部所需设备权限，方可解锁查看账单详情。
  3. 受害者在强迫流程引导下逐项授予 `com.deviceshield.service` 无障碍服务权限（赋予木马屏幕捕获、键盘记录、GUI 输入抓取及输入注入能力）以及电池优化豁免权；应用随即将当前权限状态以 POST 请求上报至 `info-payeasy[.]com/api/public/perm-status`，并调用 `android.app.IActivityManager.setServiceForeground` 确立前台持久化驻留。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 应用 `Device Shield` 自称“安全与存储优化工具（security and storage optimization tool）”，作为查看账单详情前的强制安全校验环节，提示受害者先点击启动手机扫描并授予全部设备权限后才能返回账单页。

#### 阶段 4：跨平台监控收割、动态覆盖层钓鱼与基础设施快速轮换

* **行为序列与强迫交互**：
  1. 完成权限授予与 `/api/agent/register` 注册后，受控终端进入 `CANIS C2 超高度端末識別` 管理后台，定时向 `/api/agent/heartbeat` 发送心跳并轮询 `/api/agent/commands` 接收操作员指令（浏览器端与移动端代理共支持 20 余项监控与控制命令）。
  2. 操作员可下发指令执行实时 GPS 跟踪（`Continuous_location`）、相机偷拍与多帧视频流回传（`Camera_capture` / `camera_stream`）、麦克风与视频录制（`record_audio` / `record_video`）、联系人/短信/媒体清单（`media_inventory`）窃取，以及通过 `Phishing_overlay` 在任意活跃应用或网页之上动态注入凭证收集覆盖层、借助注册的 ServiceWorker 执行任意代码。
  3. 在配套桌面端载荷中，面向企业 Windows 终端包含 PowerShell Active Directory 域枚举脚本，面向 Linux/Unix 终端则创建名为 `sysupdate` 的 Systemd 服务（每 30 秒自动重启）维持持久化并通过 `subprocess` 执行 Shell 命令。
  4. 2026 年 3 月 21 日服务器未授权 API 暴露后数小时内，攻击者迅速加固访问权限，并在同台主机（`161.33.154[.]144`）签发 Cloudflare 代理证书，上线新钓鱼域名 `americanexpress-site[.]com`，部署包含 `/api/proxy/` 与 `/aitm_capture` 接口的日语美国运通账户 AiTM 凭证窃取页面继续作案。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（`americanexpress-site[.]com` 呈现标准美国运通日语信用卡登录页面，未再要求下载应用）。

---

### 真实样本静态逆向与代码对抗特征

* **Canvas 2D GPU 硬件指纹采集脚本（源自 `FingerprintPage.generate_html()`，参考自 Operation Triangulation 技术）**：

```javascript
const canvas = document.createElement('canvas');
canvas.width = 400;
canvas.height = 100;
const ctx = canvas.getContext('2d');
ctx.textBaseline = 'top';
// 異なるフォント、色、透明度を組み合わせて描画
ctx.font = 'bold 28px "Arial", sans-serif';
ctx.fillStyle = '#f60';
ctx.fillText('CANIS', 10, 10);
ctx.font = 'italic 24px "Times New Roman", serif';
ctx.fillStyle = '#36c';
ctx.fillText('FP', 180, 10);
ctx.font = '20px "Helvetica", "Roboto", sans-serif';
ctx.fillStyle = '#282';
ctx.fillText(DEVICE_ID.slice(-6), 260, 10);
// 複雑な図形描画
ctx.beginPath();
ctx.arc(300, 60, 30, 0, Math.PI * 2);
ctx.fillStyle = '#a0a';
ctx.fill();
ctx.strokeStyle = '#0aa';
ctx.lineWidth = 3;
ctx.strokeRect(50, 50, 150, 30);
// シャドウ
ctx.shadowColor = '#000';
ctx.shadowBlur = 10;
ctx.fillStyle = '#f0f';
```

* **服务端架构与暴露 API 端点特征**：
  * 前端管理界面由压缩后的 React 代码（`info-payeasy[.]com/assets/index-DdmV8luQ.js`）构建，直接引用 `/api/c2/commands`、`/api/module-deployments`、`/api/stats` 与 `/api/payloads`（`/payloads`）等内部接口；未鉴权暴露时可直接读取 17 项载荷 JSON 列表（如 Payload #1 `fishi名列` 内嵌调试日志 `console.log("Phishing page active - credentials will be captured via C2");`、Payload #2 `iOS専用`、Payload #3 `Android専用アップデート`、Payload #15 投递校验器、Payload #16 Canis C2 主体）。
  * Canis C2 后端完全基于 Python 标准库 `http.server` 与 SQLite 实现，零第三方依赖，表结构记录设备 ID、首次/末次活跃时间戳、IP、User-Agent、系统名称与版本、设备型号、品牌及活动 ID（`CANIS_2026_FEB`）；另在同一主机运行 PostgreSQL（5432 端口）用于扩展存储窃取凭证。
  * 在测试日志中曾因 `media_inventory` 指令返回操作员本地 Windows 构建路径：`C:\Users\cotti\Downloads\aitm-phishing-platform\android-complete-20260309-230759`。
* **iOS 沙箱阻断评估逻辑（`ComprehensiveDeliveryValidator`）**：
  * `BlastDoor`：检查是否启用，若激活则基础成功率下调 10%，且当评估无法绕过时直接将成功概率置为 `0.01`。
  * `Media pipeline isolation`（媒体管道隔离）：若激活则基础成功概率下调 30%。
  * `ImageIO sandbox`：若激活则基础成功概率下调 40%，并在输出报告中附加显式沙箱逃逸要求。
  * 整个代码库包含大量详尽的评估报告字段、日语注释与结构化输出，呈现明显的 LLM 辅助开发特征。
* **MITRE ATT&CK 映射特征**：
  * `T1660` Phishing（日语账单与系统更新钓鱼）
  * `T1541` Foreground persistence（`android.app.IActivityManager.setServiceForeground`）
  * `T1430` Location Tracking（`Continuous_location`）
  * `T1512` Video Capture（`Camera_capture`、`camera_stream`）
  * `T1429` Audio Capture（`record_audio`、`record_video`）
  * `T1411` Input Prompt（`Phishing_overlay` 动态覆盖层）
  * `T1516` Input Injection（无障碍服务 `com.deviceshield.service`）
  * `T1623` Unix Shell（Linux/macOS `subprocess` 执行）
  * `T1655.001` Masquerading（Linux `sysupdate` Systemd 服务）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Canis C2 Exposed: Cross-Platform Surveillance Framework Targeting Japan with Security Configuration Profile Lures - Hunt.io](https://hunt.io/blog/canis-c2-exposed-cross-platform-surveillance-framework-japan)
