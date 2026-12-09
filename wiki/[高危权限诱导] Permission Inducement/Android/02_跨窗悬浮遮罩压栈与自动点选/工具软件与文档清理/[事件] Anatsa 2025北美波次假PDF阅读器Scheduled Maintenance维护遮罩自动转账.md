# [事件] Anatsa 2025 北美波次假 PDF 阅读器（Document Viewer - File Reader）诱导开启无障碍与 Scheduled Maintenance 维护遮罩自动转账

* **攻击类型**：高危权限诱导 / Android 银行木马（Google Play 正规工具壳延迟投毒 → 假更新侧载二阶段载荷 → 仿系统无障碍教学浮层诱导授全权无障碍 → 全屏假银行维护遮罩掩护后台自动转账 ATS 与覆盖层/键盘记录窃密）
* **活跃时间与地区**：2020 年起周期性活跃；本次北美专波为至少第 3 次定向瞄准**美国与加拿大**移动银行用户。诱饵应用上架官方商店正常运营约 **6 周**、冲入美区 Google Play「Top Free Tools」前三且下架前下载量突破 **50,000+**；恶意更新投放窗口为 **2025 年 6 月 24 日—6 月 30 日**（ThreatFabric 于 **2025 年 7 月 8 日**披露）。
* **涉事软件与样本**：
  * **一阶段 Google Play 诱饵**：`Document Viewer - File Reader`（开发者账号 `Hybrid Cars Simulator, Drift & Racing`，50K+ 下载，USK 全年龄分级）
  * **二阶段本机落盘实测样本**：
    1. `PDF AI: Add-on`（包名 `com.kazdahlus.wnzomrdkv`，SHA-256 `90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21`）
    2. `PDF Reader: Update`（包名 `com.clnvyokcv.bgvpowkic`，SHA-256 `262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店正常上架与自然引流（6 周养号）

* **行为序列与强迫交互**：
  1. 攻击者在官方 Google Play 商店注册开发者账号 `Hybrid Cars Simulator, Drift & Racing`，上传一款完全合规、功能真实可用的文档查看应用 **`Document Viewer - File Reader`**（Anatsa 历次波次常伪装为 PDF 阅读器、手机清理器或文件管理器）。
  2. 商店详情页以五张彩色功能卡片重点突出 `XLS / PDF / DOC / PPT / TXT` 快速预览能力，凭借正常体验自然冲入美国区 Google Play **「Top Free Tools（免费工具榜）」前三名**。
  3. 保持完全干净无毒状态持续运营约 **6 周**，顺利通过上架审核并积累 **50,000+（逾 5 万）**真实下载基数，为后续短窗口集中投毒做好准备。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店页面诱饵文案（源自 ThreatFabric 披露原图）】**
> * 应用标题：`"Document Viewer - File Reader"`（文档查看器 - 文件阅读器）
> * 简介原话：`"Are you looking for an application that can QUICKLY OPEN FILE FORMATS on your mobile phone?"`（中文译文：您正在寻找一款能在手机上快速打开各类文件格式的应用吗？）
> * 五张功能引导卡：`"XLS - Read & view all sheet files"` / `"PDF - Read & view all Pdf files"` / `"DOC - Easy to read your document"` / `"PPT - Read & view all presentations files"` / `"TXT - Read & view all Text files"`

* **阶段实景图示（来源：ThreatFabric 2025-07-08 安全报告原图）**：

![阶段 1 实景（报告原图）：Google Play 商店中伪装为正规文档阅读器的 Anatsa 一阶段诱饵 Document Viewer - File Reader（50K+ 下载，开发者 Hybrid Cars Simulator, Drift & Racing）](../../../../assets/report_screenshots/perm/threatfabric_anatsa_2025_na_overlay.png)

---

#### 阶段 2：短窗口热更新与假更新侧载二阶段载荷

* **行为序列与强迫交互**：
  1. 在 **2025 年 6 月 24 日—6 月 30 日**仅 7 天的短暂投毒窗口内，攻击者向已安装的干净文档阅读器推送应用更新，在其中嵌入恶意释放器（Dropper）代码。
  2. 受害者打开阅读器时，Dropper 借口需要安装「PDF 更新」发起外部 APK 下载，把真正的 **Anatsa 二阶段木马载荷**作为独立应用（实测在野样本伪装为 `PDF Reader: Update` 或 `PDF AI: Add-on`）侧载安装至设备。
  3. 当 Android 弹出未知来源安装限制时，前置诱导用户放行「允许安装未知应用」开关以完成二阶段安装。
* **真实诱骗原话 / 界面文案**：

> **【假更新侧载诱饵（源自 ThreatFabric 原文逐字）】**
> * 触发下载借口：`"PDF Update"`（中文译文：PDF 更新）
>
> **【二阶段独立应用伪装名（源自本机落盘实测样本）】**
> * `"PDF Reader: Update"` / `"PDF AI: Add-on"`

---

#### 阶段 3：端内仿系统无障碍教学浮层与强迫授权

* **行为序列与强迫交互**：
  1. 二阶段载荷安装启动后（以本机 Android 模拟器实跑样本 `PDF AI: Add-on` / `90c41e52f5ac` 为实证），立即在应用界面内绘制一张**高仿系统无障碍（Accessibility）设置页的教学浮层**，顶部标题栏显示 `PDF AI: Add-on`，下方伪造 `Recommended for you`、`TalkBack`、`Spoken assistance`、`Visibility enhancements`、`Hearing enhancements`、`Interaction and dexterity`、`Advanced settings`、`Installed apps` 等全套系统级列表项。
  2. 在 `Installed apps` 行叠加醒目红字提示与一枚深灰色大号向右箭头浮标 `>`，同时在屏幕最底端悬浮亮红色警告横幅，形成高紧迫感视觉强迫，引导用户点击大号箭头直接跳转。
  3. 用户点击后被直接带入真实的 Android 系统 **`Accessibility → DOWNLOADED APPS`** 列表页，列表内突出显示处于 `Off` 状态的 `PDF AI: Add-on`（暗红底 `Ai` 图标），诱导受害者点入并授予完整无障碍服务权限。
* **真实诱骗原话 / 界面文案**：

> **【端内无障碍强迫诱导浮层原话（源自本机模拟器实跑样本 `90c41e52f5ac` 实拍）】**
> * 底部红色悬浮横幅：`"Tooltip: You need to enable Accessibility"`（中文译文：提示：您需要启用无障碍服务）
> * `Installed apps` 处叠加红字：`"You need to enable Accessibility"`（中文译文：您需要启用无障碍服务）
> * 引导路径关键界面项：`"Accessibility"` → `"Installed apps"` → 真实系统页 `"DOWNLOADED APPS"` → `"PDF AI: Add-on"`

* **阶段实景图示（来源：本机 Android 模拟器实跑样本 `90c41e52f5ac` 动态实拍）**：

![阶段 3 实景 Step 1（本机实拍）：PDF AI: Add-on 启动后展示高仿系统 Accessibility 教学页，叠加红字提示、大号箭头 > 与底部红条 Tooltip: You need to enable Accessibility](../../../../assets/samples/android/90c41e52f5ac_emu_step1.png)

![阶段 3 实景 Step 2（本机实拍）：点击引导箭头后跳转至真实 Android 系统 Accessibility → DOWNLOADED APPS 列表，定位 Off 状态的 PDF AI: Add-on 诱导开启](../../../../assets/samples/android/90c41e52f5ac_emu_step2.png)

---

#### 阶段 4：假银行「计划维护」全屏遮罩与后台自动转账（ATS 收割）

* **行为序列与强迫交互**：
  1. 获得无障碍服务与设备接管权限后，Anatsa 从远程 C2 服务器拉取可随时动态下发更新的目标金融机构清单（本波次大幅扩充了美国与加拿大本土移动银行 App 目标）。
  2. 当受害者尝试打开目标手机银行 App 时，Anatsa 立即在其最顶层覆盖一张全屏**「系统计划维护」欺骗遮罩（Deceptive Overlay）**，一举达成两个目的：① 彻底遮蔽木马正在银行 App 内执行的恶意界面操作；② 借“例行维护稍后恢复”安抚受害者不去拨打银行客服电话，最大限度延后欺诈发现时间。
  3. 在遮罩掩护下，木马一方面通过覆盖层与键盘记录（Keylogging）窃取网银账号密码实施账户接管（ATO），另一方面依托无障碍远程控制能力直接在受感染设备上自动填单发起**全自动欺诈转账（ATS）**。
* **真实诱骗原话 / 界面文案**：

> **【全屏银行维护遮罩原话（源自 ThreatFabric 原文逐字）】**
> * 遮罩标题：`"Scheduled Maintenance"`（中文译文：计划维护）
> * 遮罩正文：`"We are currently enhancing our services and will have everything back up and running shortly. Thank you for your patience."`（中文译文：我们正在升级优化服务，很快即可恢复正常运行。感谢您的耐心等待。）

---

### 真实样本静态逆向与代码对抗特征

1. **样本 A · `PDF AI: Add-on`（`com.kazdahlus.wnzomrdkv` · `90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21`）**
   * **结构与反解析对抗**：`minSdk=24 / targetSdk=28`，体积 `3,359,905` 字节，AOSP 测试证书签名（`META-INF/ANDROID.RSA`），单 `classes.dex`（无 `.so`）；篡改 APK 的 ZIP 压缩方法标记以干扰常规静态拆包工具（标准 `zipfile` 直接报不支持的压缩方法）。
   * **良性大厂资产混杂对抗**：在 `assets/` 内刻意塞入华为 HMS 路由配置（`assets/grs_sdk_global_route_config_opendevicesdk.json`、`grs_sdk_server_config.json`）与 `assets/MgmiWebViewJavascriptBridge.js` 等无关大厂良性文件稀释静态特征向量；本机模拟器实跑（见上方阶段 3 实拍图）直接验证其启动即触发仿系统无障碍强迫诱导。
2. **样本 B · `PDF Reader: Update`（`com.clnvyokcv.bgvpowkic` · `262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c`）**
   * **结构与反静态分类伪装**：`targetSdk=31`，包内 127 个条目、单 `classes.dex` 及 5 份 HTML/JS 资产（`fontsize_setting_template.html`、`performance.html`、`error_auth.html`、`timepollyfill.js`、`404.html`）；同样采用非标准 ZIP 压缩标记反解析，并混入新浪新闻等无关商业 App 资产（`assets/easygo.json`、`assets/PlayerIdToWeiboIdMapTable.json`）干扰静态分类。
   * **无障碍与动态加载机制**：注册无障碍服务并开启全事件监听、窗口内容读取与手势模拟能力（`android:canRetrieveWindowContent="true"`、`android:canPerformGestures="true"`、`android:isAccessibilityTool="true"`），配合 `DexClassLoader` 动态加载银行覆盖层与自动转账（ATS）核心载荷。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: Anatsa Targets North America; Uses Proven Mobile Campaign Process (2025-07-08)](https://www.threatfabric.com/blogs/anatsa-targets-north-america-uses-proven-mobile-campaign-process)
  * [ThreatFabric (延伸分析): Anatsa hits UK and DACH with new campaign](https://www.threatfabric.com/blogs/anatsa-hits-uk-and-dach-with-new-campaign)
* **真实下载样本（永久留存于本地样本总库）**：
  * **样本 A (`PDF AI: Add-on`)**：[MalwareBazaar `90c41e52f5ac...`](https://bazaar.abuse.ch/sample/90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21/) ｜ 原包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_90c41e52f5ac_90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21.zip` ｜ 解包 APK：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_90c41e52f5ac57b8.apk`
  * **样本 B (`PDF Reader: Update`)**：[MalwareBazaar `262e1c40fb33...`](https://bazaar.abuse.ch/sample/262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c/) ｜ 原包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_262e1c40fb33_262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c.zip` ｜ 解包 APK：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_262e1c40fb33ac2c.apk`
