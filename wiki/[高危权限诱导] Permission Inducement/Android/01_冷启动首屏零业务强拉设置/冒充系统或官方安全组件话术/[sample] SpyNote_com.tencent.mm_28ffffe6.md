# [sample] SpyNote 盗用微信包名并伪装 NextGen mParivahan 的高危权限诱骗样本（28ffffe6）

* **攻击类型**：Android 远控木马 / 伪装包名与高危权限诱导（无障碍服务滥用、设备管理器提权、跨窗诱导与后台保活）
* **活跃时间与地区**：2026 年 11 月 19 日（MalwareBazaar 首次捕获时间 `2026-11-19 21:30:06`） · 归档元数据记录显示名 `NextGen mParivahan`（归档元数据未披露具体地域受害人数与涉案金额）
* **涉事软件与样本**：伪装包名 `com.tencent.mm`（盗用微信官方包名），归档元数据记录应用显示名 `NextGen mParivahan` · 恶意家族 `SpyNote`（`SpyNote / SpyMax` 系） · 原始样本文件名 `3d90fc1fc22b1949e542eb6422af7b15.apk`（体积 `3,623,491` 字节） · 高危权限涵盖 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`BIND_VPN_SERVICE`、`BIND_INPUT_METHOD`、`DISABLE_KEYGUARD`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO` · SHA-256 `28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec` · 本地归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_28ffffe619b6_28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_28ffffe619b6ad1f.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：包名冲突伪装与侧载安装

* **行为序列与强迫交互**：
  1. 攻击者构造并传播恶意 APK（`3d90fc1fc22b1949e542eb6422af7b15.apk`），包名设置为微信官方包名 `com.tencent.mm`，而归档元数据记录的桌面显示名称为 `NextGen mParivahan`，呈现典型的包名与应用名身份冲突特征。
  2. 样本 `minSdk=21`、`targetSdk=29`，使用高混淆随机包名与类名命名其内部 Activity 与 Service 组件，且静态归档中 `dex_count=0`、无 `.so` 文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：应用启动与风险告警前置诱导（同行为序列界面参照）

* **行为序列与强迫交互**：
  1. 静态关键词检索在样本中命中 `update`、`pin`、`wallet`、`install`、`overlay`、`chrome`、`security`、`verify`、`bank`、`credit` 等敏感诱骗词汇，未检索到明文 UI 登录密码框文本。
  2. 参照同行为序列的权限诱导流程，攻击者常以系统更新、安全校验或故障告警为前置话术制造紧迫感，引导受害者点击进入系统设置或权限授予页面（由于本样本 `dex_count=0`，实际界面的精确文本未在静态字节中暴露）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（本机实拍 · 同行为序列界面参照）：伪造系统安全扫描与设备告警前置诱导流转参照（画面实景：8 步真机状态流转，伪装杀毒扫描告警页显示 RISKY/IN DANGER 风险提示并诱导点击底部 GRANT/ENABLE NOW 开启高危防护权限）](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 3：系统无障碍列表跨窗催权与后台保活授权（同行为序列界面参照）

* **行为序列与强迫交互**：
  1. 清单层面声明 `SYSTEM_ALERT_WINDOW`（悬浮窗）与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（忽略电池优化），且底层权限关键词命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService` 与 `BIND_DEVICE_ADMIN`。
  2. 在同序列的跨窗诱导机制中，恶意应用会在系统设置或无障碍列表页顶部叠加悬浮通知或遮罩提示卡片，持续引导用户完成无障碍授权或允许应用始终在后台运行，并在获权后实施防撤权驻留与阻断返回。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（本机实拍 · 同行为序列界面参照）：系统无障碍列表页顶部并发叠加跨窗引导卡片与后台保活弹窗参照（画面实景：顶部白色通知卡片显示 Install-app 与 Update/Attention required，背景为列出 Install-app、media player(Off) 的设置页，中央弹出 Let app always run in background? 对话框，含 Deny/Allow 按钮）](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：设备接管、短信拦截与远控窃密能力

* **行为序列与强迫交互**：
  1. 样本共声明 31 项权限，除无障碍服务与设备管理器绑定外，清单还包含 `READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`REQUEST_INSTALL_PACKAGES`、`BIND_VPN_SERVICE`、`BIND_INPUT_METHOD` 与 `DISABLE_KEYGUARD`。
  2. 在获取上述敏感权限后，木马在能力边界上覆盖短信及通讯录读取、音视频采集、静默安装二次载荷及屏幕/输入层接管（注：因静态包 `dex_count=0`，清单中声明的 `BIND_VPN_SERVICE`、`BIND_INPUT_METHOD` 等能力无法在静态层验证运行期是否真实调用）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包结构与静态遮蔽特征**：
  * 归档共 `435` 个条目，体积 `3,623,491` 字节；`minSdk=21`、`targetSdk=29`；`Flutter libapp.so = False`、`UniApp = False`、内置 WebView 资产 = `False`。
  * `dex_count=0` 且无 `.so` 文件，未在静态资源中提取到明文外联 URL；所有组件名均采用高长度随机混淆字符串。
* **高危权限与系统服务声明（共 31 项权限，关键项摘录）**：
  * `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`BIND_DEVICE_ADMIN`、`BIND_VPN_SERVICE`、`BIND_INPUT_METHOD`、`DISABLE_KEYGUARD`
  * `android.permission.SYSTEM_ALERT_WINDOW`、`android.permission.REQUEST_INSTALL_PACKAGES`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.FOREGROUND_SERVICE`
  * `android.permission.CALL_PHONE`、`android.permission.CAMERA`、`android.permission.READ_CONTACTS`、`android.permission.READ_SMS`、`android.permission.SEND_SMS`、`android.permission.RECORD_AUDIO`
* **核心组件拓扑（高度随机化类名实测枚举）**：
  * **Activities（前 12 个）**：
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6kYlJO67`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6bxqkG55`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6XVLHn31`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6utYfS119`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6kaIad128`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6CYdNZ140`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6uMxDX120`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6druGV111`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6CWhPr69`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6fFmxI93`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6ocDMs94`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6KosYj109`
  * **Services（前 10 个）**：
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6dRFVL76`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6nSsAP24`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6icJWw90`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6NVnDQ28`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6zrxWI48`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6yVghL62`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6sltWG132`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6aEgDk72`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6njgBS74`
    * `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6eVKQk35`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec）](https://bazaar.abuse.ch/sample/28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec/)
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec/`
  * 完整 SHA-256：`28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_28ffffe619b6_28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_28ffffe619b6ad1f.apk`
