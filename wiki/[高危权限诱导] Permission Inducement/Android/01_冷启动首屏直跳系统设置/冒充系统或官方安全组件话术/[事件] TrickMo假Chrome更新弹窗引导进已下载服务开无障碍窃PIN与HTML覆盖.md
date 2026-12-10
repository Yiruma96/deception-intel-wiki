# [事件] TrickMo假Chrome更新弹窗引导进已下载服务开无障碍窃PIN与HTML覆盖

* **攻击类型**：高危权限诱导 / 银行木马伪装更新与无障碍服务滥用（涉及防御规避、权限提升与凭据窃取三类核心战术）
* **活跃时间与地区**：2024 年 6 月初捕获新型变种，2024 年 9 月 10 日由 Cleafy Labs 公开披露 · 目标覆盖德语区（德国、奥地利、瑞士）与英语区（英国、美国）安卓用户 · 因攻击者 C2 运维配置失误，暴露约 12 GB 受害者敏感外传数据（含登录凭证、操作日志、护照/银行卡照片及多款银行与加密货币平台覆盖页面）
* **涉事软件与样本**：伪装为 `Google Chrome` 浏览器的释放器（Dropper）APK，内置次级恶意包 `assets/base.apk` 并伪装命名为 `"Google Services"`（仿冒 Google Play Services）；恶意家族 `TrickMo`（TrickBot 团伙移动端演进分支）；核心样本包名 `dreammes.ross431.in`，动态解包类 `com.turkey.inner.Uactortrust`（采用 `JSONPacker` 与畸形 ZIP 混淆），自动化点击模块 `Clicker`（配 `clicker.json`）；高危权限聚焦安卓无障碍服务（Accessibility Service）、悬浮窗、默认短信应用接管及锁屏/通知控制（注：Cleafy 出于受害者隐私保护按 TLP-AMBER 协议未公开原始 C2 与哈希 IOC）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Chrome 释放器投放与极简权限掩护

* **行为序列与强迫交互**：
  1. 攻击者通过仿冒 `Google Chrome` 浏览器的释放器 APK 向目标安卓用户投放载荷；释放器本身仅保留单一“应用更新”逻辑且在安装期申请极少权限，以降低安全软件和用户的初始警觉。
  2. 释放器在资源目录 `assets/base.apk` 中隐藏真正的 TrickMo 载荷，并套用与主载荷相同的反分析混淆措施。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用外引流具体话术。

#### 阶段 2：假借系统服务过期诱导安装“Google Services”载荷

* **行为序列与强迫交互**：
  1. 受害者打开伪装 Chrome 应用后，界面立即弹出阻断式警告窗，谎称设备上的 Google Play 服务版本过旧，必须更新至指定版本号才能保证 Chrome 正常运行，且弹窗仅保留单一确认按钮。
  2. 用户点击确认后，释放器随即引导安装内嵌的恶意 APK，新应用伪装为官方 `"Google Services"`（仿冒 Google Play Services 图标与 `Google Inc.` 署名）。
* **真实诱骗原话 / 界面文案**：

> **【释放器伪造更新警告弹窗】**
> * `"Update Google services"`（更新 Google 服务）
> * `"You are using an outdated version of Google Play services. - New version 24.20.13 (183004-871692384). Update google services for the correct Chrome work."`（您正在使用过时的 Google Play 服务版本——新版本 24.20.13 (183004-871692384)。请更新 Google 服务以确保 Chrome 正常运行。）
> * 按钮文案：`"CONFIRM"`（确认）

#### 阶段 3：分步图文引导进入“已下载服务”开启无障碍并实施自授权

* **行为序列与强迫交互**：
  1. 恶意 `"Google Services"` 启动后展示仿冒 Google Play 风格的引导界面，以“确保应用正常运行”为由，按三步明文指示受害者前往系统设置中的 `"Downloaded Services"`（已下载服务）并激活该应用的无障碍服务。
  2. 一旦受害者在系统确认页批准无障碍权限，木马立即激活内置的 `Clicker` 自动化点击引擎（结合德语/英语双语界面词库），在后台自动同意各类附加高危权限、解除锁屏保护、拦截系统更新、禁用安全防护并阻断用户进入应用信息页执行卸载操作。
* **真实诱骗原话 / 界面文案**：

> **【伪装 Google Services 无障碍开启分步引导页】**
> * `"Activate Accessibility services for the correct application work."`（激活无障碍服务以保障应用正常运行。）
> * `"Step 1. - Go to Settings"`（第一步：前往设置）
> * `"Step 2. - Open \"Downloaded Services\""`（第二步：打开“已下载服务”）
> * `"Step 3. - Activate services for the Google services"`（第三步：为 Google services 激活服务）
> * 按钮文案：`"Go to Settings"`（前往设置）

![阶段 3 实景（报告原图）：TrickMo 释放器弹出伪造 Google 服务更新提示（左）、恶意应用展示三步无障碍引导页（中）并诱导用户在系统页授予完全控制权（右）的完整诱骗链](../../../../assets/report_screenshots/p1_perm/www-cleafy-com-c3814de1aa_f193eac0.png)

#### 阶段 4：HTML 覆盖钓鱼、OTP 劫持与端内欺诈（ODF）全量收割

* **行为序列与强迫交互**：
  1. 站稳脚跟后，木马上报设备型号、手机号及已安装应用清单，按需拉取针对性的 HTML 覆盖注入页（覆盖如 ATB Mobile、Alpha Bank 等银行客户端及 Binance 等加密交易平台），窃取账号密码、PIN 码及交易凭证。
  2. 借助无障碍服务与远程指令集，木马可切换默认短信应用或隐匿通知以截获短信与验证器 OTP，支持录屏、键盘记录、黑屏遮罩、VNC 远程控制及相册照片全量回传，从而实施高隐蔽性的端内欺诈（On-Device Fraud）与身份盗用；此外，其 C2 服务器因缺乏访问鉴权导致约 12 GB 含受害者凭证与身份证件照的窃取数据面临二次泄露风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 HTML 覆盖页内部具体交互原话。

---

### 真实样本静态逆向与代码对抗特征

* **畸形 ZIP 与 JSONPacker 双层反分析**：释放器与主载荷均在 APK 压缩结构中刻意构造与 `AndroidManifest.xml`、`classes.dex` 同名的目录条目，诱导常规解压及静态反编译工具（如部分 JADX 流程）发生文件覆写或解析异常；同时采用 `JSONPacker` 隐藏真实恶意包 `dreammes.ross431.in`，在运行期由解包类 `com.turkey.inner.Uactortrust` 动态解密并加载核心 DEX 逻辑。
* **配置驱动的无障碍自动点击对抗**：木马通过 `Clicker` 组件配合可远程热更新的 `clicker.json` 规则，匹配德语与英语系统界面关键词，实现自动授信、抑制系统更新及反卸载回环，形成从单次人工授权到全机接管的权限放大机制。
* **多模态远程操控与防御缓解要点**：解包后的木马集成了短信劫持、动态 HTML 覆盖注入、屏幕录制、VNC 远控与相册窃取等复合能力。端侧防御应重点阻断非官方渠道释放器诱导安装次级 APK 的链路，对在界面中明示跳转“设置 → 已下载服务”开启无障碍的应用触发高危告警，并利用系统受限设置与 Play Protect 机制约束侧载应用的无障碍绑定能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cleafy Labs: A New TrickMo Saga & Data Leak](https://www.cleafy.com/cleafy-labs/a-new-trickmo-saga-from-banking-trojan-to-victims-data-leak)
