# [sample] TeaBot_PDFAISixBlankActivities_2211e5b7（假 PDF AI 文字识别器六业务 Activity 与无障碍服务空标签 + 反射注入 DEX）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（假工具应用内克隆系统无障碍菜单 + 空白服务标签掩盖 + 反射解密二阶段 DEX 注入）
* **活跃时间与地区**：2022 年收录在野样本（本机分析日期 2026-12-06）· 具体投放地区与受害规模未在单包档案中披露
* **涉事软件与样本**：伪装应用名 `PDF AI: TEXT RECOGNISER`（包名 `com.sdfabfnf.efpkfohw`，体积 `4,791,775` 字节）；恶意家族 `TeaBot`（归属 `Anatsa / TeaBot`）；加载器 Activity `KoRErkHpuBNWucj`；加密壳类 `com.hboso.flixxi.b`；声明 34 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`）；SHA-256 `2211e5b751634ef3681bff599b25d57f47f1593bc27aeb83273ee63a64d62e25`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/TeaBot_2211e5b75163_2211e5b751634ef3681bff599b25d57f47f1593bc27aeb83273ee63a64d62e25.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TeaBot_2211e5b751634ef3.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：PDF 识别工具伪装投递与冷启动反射加载

* **行为序列与强迫交互**：
  1. 样本以实用文档工具 `PDF AI: TEXT RECOGNISER` 作为桌面显示名称与伪装主题，包名为随机生成的 `com.sdfabfnf.efpkfohw`。
  2. 用户启动应用后，加载器 Activity `KoRErkHpuBNWucj` 在运行期调用壳类 `com.hboso.flixxi.b#a`（使用单字节异或混淆字符串）反射解密并注入加密的二阶段 DEX 载荷，将真实恶意逻辑隐藏于外部动态加载层中。
* **真实诱骗原话 / 界面文案**：原文未披露安装分发渠道页具体推广话术。

#### 阶段 2：应用内高仿系统「无障碍」菜单与提示条强迫诱导

* **行为序列与强迫交互**：
  1. 启动后，`KoRErkHpuBNWucj` 立即在应用内部渲染出一个仿冒系统设置样式的 `Accessibility` 界面，顶部仍保留应用伪装名 `PDF AI: TEXT RECOGNISER`。
  2. 界面主体直接照搬系统无障碍菜单结构，依次列出 `Screen reader`、`Visibility enhancements`、`Hearing enhancements`、`Interaction and dexterity`、`Advanced settings`、`Installed services`（标示 `5 services`）、`About Accessibility` 与 `Contact Us`，降低受害者进入真实系统设置时的警惕。
  3. 界面底部叠加醒目的红底悬浮提示条与方向箭头图标，明确催促受害者开启无障碍权限；真机运行实测在本步终止，未出现系统通知横幅或额外遮罩层。
* **真实诱骗原话 / 界面文案**：

> **【高仿系统无障碍引导页界面文案（真机 UTG 实采）】**
> * `"PDF AI: TEXT RECOGNISER"`（顶部伪装应用标题：PDF AI 文字识别器）
> * `"Accessibility"`（页面标题：无障碍）
> * `"Screen reader — Get spoken audio guidance and special controls that help you navigate without needing to see the screen."`（屏幕阅读器——获取语音音频引导和特殊控制，帮助您在无需查看屏幕的情况下进行导航。）
> * `"Visibility enhancements — Change size, contrast, and colour to meet your needs."`（可见性增强——更改大小、对比度和颜色以满足您的需求。）
> * `"Hearing enhancements — Adjust the audio to help your hearing, or use alternatives like text."`（听力增强——调整音频以辅助您的听力，或使用文本等替代方式。）
> * `"Interaction and dexterity — Enhance or replace touch interactions and other controls."`（互动与敏捷度——增强或替换触控交互及其他控制。）
> * `"Advanced settings — Manage Direct access and other advanced functions."`（高级设置——管理直接访问及其他高级功能。）
> * `"Installed services — 5 services"`（已安装的服务——5 项服务）
> * `"Tooltip: You need enable Accessibility"`（提示：您需要启用无障碍功能）

![阶段 2 实景（本机实拍）：真机 UTG 实采界面，显示伪装应用 PDF AI: TEXT RECOGNISER 在加载器 Activity KoRErkHpuBNWucj 内渲染高仿系统 Accessibility 菜单（列出 Screen reader、Hearing enhancements、Installed services 5 services 等），底部叠加红底提示条 Tooltip: You need enable Accessibility](../../../../assets/samples/android/2211e5b75163_utg_storyboard.png)

#### 阶段 3：全空标签无障碍服务注册与无说明授权掩盖

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中静态声明了 `BIND_ACCESSIBILITY_SERVICE` 权限与无障碍服务组件，但真实服务实现隐藏在二阶段加密载荷内。
  2. 样本刻意将无障碍服务以及全部 6 个业务 Activity 的 `android:label` 均置为空字符串（`""`），使之与桌面显示名 `PDF AI: TEXT RECOGNISER` 割裂；无障碍服务 XML 配置中同时省略 `android:description`，导致系统无障碍列表与授权详情页无法显示服务名称与用途说明，仅呈现为空白或回落显示包名 `com.sdfabfnf.efpkfohw`。
* **真实诱骗原话 / 界面文案**：原文未披露真实系统无障碍详情页实采文案（该服务 `android:label` 置空且未提供 `android:description`）。

#### 阶段 4：二阶段载荷获权后的远控与短信/界面窃密能力

* **行为序列与强迫交互**：
  1. 静态字节核验显示样本在 DEX 与 Manifest 层具备完整 TeaBot 窃密与远控组件引用，包括 `AccessibilityNodeInfo`、`AccessibilityService`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 与 `SYSTEM_ALERT_WINDOW`。
  2. 安装包内同时预置 7 份 HTML/JS 资产，用于在获取无障碍及悬浮窗权限后执行目标金融应用识别、覆盖层钓鱼及短信验证码拦截外传（本样本在真机动态运行至阶段 2 后未进一步触发授权跳转，后续远控交互属静态能力边界）。
* **真实诱骗原话 / 界面文案**：原文未披露内嵌 HTML/JS 覆盖层具体钓鱼文案。

---

### 真实样本静态逆向与代码对抗特征

* **DEX 容器与权限规模**：本地磁盘实测为未加壳标准 APK，包含 7 个未加密 DEX 文件（总计 `8,401,256` 字节），无商用加壳特征；`AndroidManifest.xml` 共声明 34 项权限，明文命中 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`。
* **空白标签与配置缺失对抗**：
  * 全部 6 个业务 Activity 与无障碍服务均设置 `android:label=""`，且未使用 `activity-alias` 进行显式伪装映射。
  * 无障碍配置 XML 缺失 `android:description`，阻断授权详情页的用途展示。
* **反射注入与内嵌资产**：
  * 启动后经壳类 `com.hboso.flixxi.b#a`（采用单字节异或字符串混淆）反射解密并加载二阶段加密 DEX。
  * DEX 明文命中 `AccessibilityNodeInfo` 与 `AccessibilityService`，包内共包含 7 份内嵌 HTML/JS 资产。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地样本库单包实测逆向归档）
* **真实下载样本**：
  * `TeaBot` 归档包（SHA-256：`2211e5b751634ef3681bff599b25d57f47f1593bc27aeb83273ee63a64d62e25`）：[TeaBot_2211e5b75163_2211e5b751634ef3681bff599b25d57f47f1593bc27aeb83273ee63a64d62e25.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/TeaBot_2211e5b75163_2211e5b751634ef3681bff599b25d57f47f1593bc27aeb83273ee63a64d62e25.zip)
  * `TeaBot` APK 实体（SHA-256：`2211e5b751634ef3681bff599b25d57f47f1593bc27aeb83273ee63a64d62e25`）：[TeaBot_2211e5b751634ef3.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TeaBot_2211e5b751634ef3.apk)
  * 原始样本文件：[TeaBot__2211e5b751.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TeaBot__2211e5b751.apk)
  * 真机 UTG 实测目录：[TeaBot__2211e5b751](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TeaBot__2211e5b751)
