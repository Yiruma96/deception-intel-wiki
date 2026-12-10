# [sample] Vultur 二阶段载荷 Piccolo Filemanager 四语种杀毒伪装与假 Play 商店不兼容诱饵剖析（com.trouba.terrasse / e907e2a4）

* **攻击类型**：高危权限诱导 · 二阶段 VNC 控屏银行木马（无障碍服务滥用 + MediaProjection 虚拟屏幕捕获 + 假应用商店不兼容退场烟雾弹）
* **活跃时间与地区**：2023-03-13（Vultur Wave 6 投递周期） · 内置英语、意大利语、荷兰语、法语四语种本地化诱骗文本（面向欧洲多国目标），具体感染规模与涉案金额未在单包档案中披露
* **涉事软件与样本**：恶意家族 `Vultur`（二阶段核心载荷，与一阶段 Dropper `com.piccolo.filemanager` / `bca6f9f2` 配套） · 伪装应用名 `Piccolo Filemanager` / 无障碍服务标签 `Antivirus Protection` · 包名 `com.trouba.terrasse`（大小 `2,245,401` 字节） · 签名证书 `AOSP 公开测试签名` · 核心组件 `com.trouba.terrasse.services.AcService`、`WebViewActivity`、`HelpActivity` · 关键权限/能力 `BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`createVirtualDisplay`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS` · SHA-256 `e907e2a4dc7455d068b1f5a28fbda8ea8abdb30e0c19a6200083ad2fb607961d` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Vultur_e907e2a4dc74_e907e2a4dc7455d068b1f5a28fbda8ea8abdb30e0c19a6200083ad2fb607961d.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Vultur_e907e2a4dc7455d0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：承接一阶段 Dropper 投递与隐藏入口潜伏

* **行为序列与强迫交互**：
  1. 受害者通过一阶段文件管理器 Dropper（如 `com.piccolo.filemanager` / `bca6f9f2`）放行未知来源安装后，二阶段载荷 `com.trouba.terrasse` 落地并仍显示名称为 `Piccolo Filemanager`。
  2. 在真机模拟器动态测试中，直接从 Nexus 桌面尝试启动该包并上滑打开系统应用抽屉或静态拉起 `WebViewActivity`、`HelpActivity` 与 `WorkManager` 组件时，应用未呈现常规桌面图标或独立前台界面，表明其依赖前置释放器或特定隐蔽触发条件拉起诱导流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段桌面启动时的额外提示文案。

![阶段 1 实景（本机实拍 · SHA-256 前缀 e907e2a4dc74 模拟器 UTG 跑测画面）：直接从 Nexus 桌面及系统应用抽屉触发目标包均未进入前台诱导页，持续停留在桌面与系统默认应用列表](../../../../assets/samples/android/e907e2a4dc74_utg_storyboard.png)

#### 阶段 2：四语种杀毒伪装引导开启「Antivirus Protection」无障碍服务

* **行为序列与强迫交互**：
  1. 木马在无障碍服务说明字段（`accessibility_service_description`）及引导页 HTML（`html_text_start`）中以“反病毒保护（Antivirus Protection / Protezione antivirus）”为名，宣称该服务用于检测手机参数是否遭第三方篡改。
  2. 为覆盖多国受害者，样本直接将英语（`ENG`）、意大利语（`IT`）、荷兰语、法语四语种拼接于同一说明文本中，并以意大利语网页引导文本明确教唆受害者进入“已安装服务（Servizi installati）”后点击激活 `Protezione antivirus` 开关。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务名称与多语种说明文案（资源字段实提）】**
> * `accessibility_service_label`：`"Antivirus Protection"`（防病毒保护）
> * `accessibility_service_description`：`"=== ENG\nWe are very sensitive for your safety, this service check your phone parameters from third party changes\n=== IT\nSiamo molto sensibili..."`（=== ENG 我们非常关心您的安全，此服务可检查您的手机参数是否遭到第三方更改 === IT 我们非常关心……）
>
> **【应用内意大利语分步教学 HTML 原文（`html_text_start`）】**
> * `"Grazie per averci scelto. Per motivi di sicurezza è necessario attivare il servizio Protezione antivirus. Toccare Servizi installati, quindi attivare il menu Protezione antivirus"`（感谢您选择我们。出于安全原因，必须激活“防病毒保护”服务。请点击“已安装的服务”，然后启用“防病毒保护”菜单）

![阶段 2 实景（本机实拍参照 · 同序列系统无障碍授权流转）：从 Android Accessibility 服务列表点击目标无障碍服务并弹出 Allow full control of your device 系统授权警告框](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：假 Play 商店不兼容退场烟雾弹与杀软拦截屏蔽

* **行为序列与强迫交互**：
  1. 一旦成功植入或遭遇用户排查，样本在资源表 `close_dialog_message_9/10` 中内置假冒 Google Play 弹窗提示，宣称“当前更新与 Play 商店版本不兼容，将被移除”，诱使受害者误以为可疑插件已自动卸载，从而放松警惕。
  2. 当受害者尝试打开安全软件或特定安全设置页面时，木马借无障碍劫持拦截页面并通过 `toast_blocked_package` 弹出 `"Temporarily Unavailable"`（暂不可用）提示予以阻断。
  3. 后台同步激活 `MediaProjection` 录屏、`createVirtualDisplay` 虚拟显示与 `keyguard_pin_check` 锁屏密码探测能力，实现持续性的 VNC 远程控屏与凭据窃取。
* **真实诱骗原话 / 界面文案**：

> **【反排查假退场弹窗（`close_dialog_message_9/10`）】**
> * `"This update is incompatible with the current version of the Play Store and will be removed"`（此更新与当前版本的 Play 商店不兼容，将被移除）
>
> **【安全应用拦截提示（`toast_blocked_package`）】**
> * `"Temporarily Unavailable"`（暂不可用）

---

### 真实样本静态逆向与代码对抗特征

* **基础包体与签名**：未加壳标准 APK，体积 `2,245,401` 字节，仅含 **1 个未加壳 DEX**（`2,237,728` 字节），未检出商用加壳特征；使用 **AOSP 公开测试签名**签发。
* **清单权限与无障碍服务**：
  * `AndroidManifest.xml` 共声明 **26 项权限**。
  * 注册无障碍核心服务 `com.trouba.terrasse.services.AcService`（对外显示标签 `"Antivirus Protection"`）。
* **高危能力与敏感 API 命中**：
  * 静态字节命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`createVirtualDisplay`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS`。
  * 具备 `keyguard_pin_check`（锁屏 PIN 校验）、`mediaprojection_capture`（屏幕录制采集）及 `virtual_display`（隐藏虚拟屏幕创建）能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页链接（本篇为本地样本实测逆向档案，关联归属事件：`[事件] Vultur 伪装McAfee Security与短信电话混合社工VNC控屏木马`）。
* **真实下载样本**：
  * SHA-256：`e907e2a4dc7455d068b1f5a28fbda8ea8abdb30e0c19a6200083ad2fb607961d`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Vultur_e907e2a4dc74_e907e2a4dc7455d068b1f5a28fbda8ea8abdb30e0c19a6200083ad2fb607961d.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Vultur_e907e2a4dc7455d0.apk`
