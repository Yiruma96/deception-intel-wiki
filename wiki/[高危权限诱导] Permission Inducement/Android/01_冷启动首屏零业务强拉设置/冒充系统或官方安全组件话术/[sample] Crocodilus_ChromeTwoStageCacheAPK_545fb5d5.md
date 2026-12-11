# [sample] Crocodilus 假 Chrome 两阶段 Cache 释放内嵌 APK 与 StandUpAlias 休眠别名木马（545fb5d5）

* **攻击类型**：密码框诱导 · 两阶段假浏览器释放器（Dropper）、无障碍权限诱导与银行/助记词覆盖层木马（Two-Stage Dropper / Accessibility & Overlay Trojan）
* **活跃时间与地区**：2025 年 · 土耳其语区（真机实测内层界面呈现土耳其语无障碍诱导页）· 样本文件体积 3,056,452 字节（含 6 个未加壳 DEX 共 163,167 字节，未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * 双层伪装显示名：`Chrome`（外层释放器与内层载荷均冒用 Google Chrome 名义）
  * 外层与内层包名：外层释放器 `stinky.massive` → 缓存释放内层 APK `sizing.catsup.thriving`
  * 休眠别名与无障碍服务类：`sizing.catsup.thriving.StandUpAlias`（`enabled=false`、`icon=@drawable/bfqstlpws`、`label=Chrome`、`targetActivity=nvSdeTFY...`）；无障碍服务类 `sizing.catsup.thriving.eWmumTIktlkbl.QcFhDbuhroJFiB`（`android:label="Chrome"`）
  * 恶意家族：`Crocodilus`
  * 高危权限与资产特征：外层 `AndroidManifest.xml` 声明 5 项权限，包含 `QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`；内嵌 15 份 HTML/JS 资产，二阶段载荷隐藏于加密 DEX
  * 样本 SHA-256：`545fb5d571cab5d861d1259d4c31cd292795189aee79041821c9d9221c570e9c`
  * 本地样本归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Crocodilus_545fb5d571cab5d8.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假 Chrome 外层释放器诱导放行未知来源安装并释放内层 APK

* **行为序列与强迫交互**：
  1. 攻击者先投递伪装为 `Chrome` 的外层释放器（包名 `stinky.massive`），通过双层“假 Chrome APK 套娃释放”规避单层静态审查与 Android 受限设置拦截。
  2. 运行后外层将内嵌的二阶段 APK（`sizing.catsup.thriving`）写入应用 `cache` 目录并触发系统安装器。真机 UTG 实测完整记录了该诱导流转：系统先弹出拦截提示要求允许 `Chrome` 安装未知应用，受害者点击 `Settings` 进入 `Install unknown apps` 打开 `Allow from this source` 开关后，再在安装确认框中点击 `Install` 完成内层 `sizing.catsup.thriving` 的落地与拉起。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段外层自绘诱骗话术（上述未知来源授权与安装确认均为触发的 Android 系统安装器标准弹窗）。

![阶段 1 & 阶段 2 实景（本样本真机实采）：SHA-256 前缀 545fb5d571ca 完整 8 帧 UTG 流转——从放行 Chrome 未知来源安装、落地内层 sizing.catsup.thriving 到弹出土耳其语“Erişilebilirlik İzni Gerekli”无障碍诱导页](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 2：内层假 Chrome 弹出土耳其语“必需无障碍权限”诱导页

* **行为序列与强迫交互**：
  1. 内层 `sizing.catsup.thriving` 拉起活动 `WjsaScCKITSBsc` 后，向受害者展示一张白底蓝橙配色卡片页（顶部带有失效的 `Chrome Icon` 图片占位符），宣称应用正常运行必须授予无障碍权限，并给出醒目的橙蓝渐变按钮引导跳转系统设置，同时底部附带“Please enable accessibility Chrome”提示。
  2. 内层注册的同名 `Chrome` 无障碍服务（`sizing.catsup.thriving.eWmumTIktlkbl.QcFhDbuhroJFiB`）具备读取窗口内容与执行屏幕手势的全权能力；同时包内潜伏 `StandUpAlias` 休眠活动别名（初始 `enabled=false`），用于后续持久化隐身唤醒或伪装切换。
* **真实诱骗原话 / 界面文案**：

> **【本样本真机实采土耳其语无障碍诱导页原话】**
> * `"Erişilebilirlik İzni Gerekli"`（需要无障碍权限）
> * `"Uygulamanın çalışabilmesi için erişilebilirlik izni vermelisiniz."`（您必须授予无障碍权限以使应用程序正常运行。）
> * `"Erişilebilirliği Etkinleştir"`（启用无障碍 — 按钮文案）
> * `"Erişilebilirlik ayarları, yüklü uygulamalar altında veya Erişilebilirlik bölümünde bulunabilir."`（无障碍设置可在“已安装的应用”下或“无障碍”部分中找到。）
> * `"Please enable accessibility Chrome"`（请为 Chrome 启用无障碍 — 底部 Toast 提示）

![阶段 2 实景（同行为序列系统无障碍列表与授权框参照）：Android 无障碍列表及“Allow ... to have full control of your device?”完全控制确认框](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：加密 DEX 隐藏网银登录与加密货币助记词倒计时钓鱼覆盖层

* **行为序列与强迫交互**：
  1. 该样本将具体多银行钓鱼覆盖页面与核心窃密逻辑藏匿于加密的二阶段 DEX 中（静态不可见），在获取无障碍权限后按 Crocodilus 家族典型机制监测目标网银或加密货币钱包切入前台。
  2. 当目标应用激活时，木马瞬时弹出全屏高仿 WebView 登录覆盖层（或家族标志性的 12 小时助记词倒计时恐吓页面），诱导受害者交出账户密码或钱包助记词。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档摘要记载本样本通过加密 DEX 藏匿移动网银登录/会话超时重登覆盖层及助记词倒计时钓鱼页面（静态取证下加密内层具体逐字 HTML 文案不可见）。

![阶段 3 实景（同行为序列通用 WebView 登录覆盖层参照）：展示仿冒登录框“Hey, Login Now”、输入栏、“Next”按钮与“Forgot password?”链接的全屏压栈流转](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：串联卡密核验与无障碍自动化窃密收割

* **行为序列与强迫交互**：
  1. 在套取登录口令后，同序列网银覆盖层攻击流常继续加载银行卡信息与 CVV 核验覆盖层，完整拼凑账户与支付卡凭据。
  2. 依托已授予的窗口内容读取与手势模拟能力，Crocodilus 可在后台静默抓取屏幕上出现的钱包助记词、验证码并自动化执行转账或篡改通信录伪造客服等后续收割动作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（同行为序列二阶段卡密核验 WebView 覆盖层参照）：白底网页展示“Enter card details”、卡组织图标、“Card number”输入框与蓝色“Continue”按钮](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **双层假 Chrome 套娃释放（Two-Stage Cache Dropper）**：
  * 外层包名 `stinky.massive` 体积仅 3,056,452 字节，Manifest 仅声明 5 项权限（含 `QUERY_ALL_PACKAGES` 与 `REQUEST_INSTALL_PACKAGES`），外层含 6 个未加壳 DEX（163,167 字节）及 15 份 HTML/JS 资产，表面权限极少以降低安装期静态告警。
  * 运行时从自身资产提取内嵌的二阶段 APK（`sizing.catsup.thriving`）写入应用 `cache` 目录并拉起安装器完成自我投递，内层再以加密 DEX 藏匿核心覆盖层与钓鱼页面。
* **休眠别名（`StandUpAlias`）与全权无障碍伪装**：
  * 内层在 `AndroidManifest.xml` 中注册禁用态 `activity-alias`：`sizing.catsup.thriving.StandUpAlias`（`enabled=false`、`icon=@drawable/bfqstlpws`、`label=Chrome`、`targetActivity=nvSdeTFY...`），可用于动态切换入口或隐蔽唤醒。
  * 无障碍服务类 `sizing.catsup.thriving.eWmumTIktlkbl.QcFhDbuhroJFiB` 将 `android:label` 伪装为 `Chrome`，同时声明读取窗口内容与执行手势的高危能力；外层在真机 UTG 跑测中虽跑通两阶段安装流程，但受环境检测或分步交互限制未在单次自动探索中完成无障碍授权闭环。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇基于本地实测样本静态逆向与真机 UTG 取证归档，暂无独立外部网页报告链接（归属内部事件索引：`[事件] Crocodilus十二小时助记词倒计时恐吓与篡改通讯录伪造银行客服木马.md`）。
* **真实下载样本**：
  * 完整 SHA-256：`545fb5d571cab5d861d1259d4c31cd292795189aee79041821c9d9221c570e9c`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Crocodilus_545fb5d571cab5d8.apk`（原归档 APK：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Crocodilus__545fb5d571.apk`；本地真机 UTG 实测目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Crocodilus__545fb5d571`）
