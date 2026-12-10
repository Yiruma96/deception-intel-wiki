# [sample] Android 2026-12 BestVPN 二阶段隐身主体（30 权限无障碍 + 通知 + VPN + 来电筛选 + 零桌面图标实样）

* **攻击类型**：高危权限诱导 · 两阶段投放（Dropper）绕过受限设置 + 无障碍/通知/VPN/来电筛选全权劫持
* **活跃时间与地区**：首次捕获日期 `2026-12-06` · 俄语系 VPN 马甲工业化投放产线（同日伴生一阶段投放器 `a2ca87cf` 及同骨架变种 `WWVPN` 样本 `99800101` / `4bd98941`）
* **涉事软件与样本**：
  * **伪装应用与包名**：`BestVPN`（包名 `com.edgelogic.reader`，`targetSdk=34`，`Launchers=0` 零桌面入口）
  * **恶意家族与原始文件**：`BestVPN-SpyRAT-Stage2`；原始交付文件 `bestvpn_stage4_svm1_core_4fc57cbb6911.apk`（`1,069,014` 字节）
  * **高危权限与组件**：核心档案记录 30 项权限（Manifest 确定性解析实测声明 35 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 等）；关键组件同时包含 `AccessibilityService`（`a11y=1`）、`NotificationListener`（`notif=1`）、`VpnService`（`vpn=1`）及来电筛选能力
  * **SHA-256**：`4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BestVPN-SpyRAT-Stage2_4fc57cbb6911_4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BestVPN-SpyRAT-Stage2_4fc57cbb6911f63c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（俄语系 VPN 投放产线引流）

* **行为序列与强迫交互**：
  1. 攻击产线以免费 VPN 工具为诱饵（同日捕获一阶段投放器 `a2ca87cf`，并观察到同日出现的 `WWVPN` 样本 `99800101` / `4bd98941` 采用完全相同的一/二阶段配对模式），引导受害者下载安装外观正常的初级投放应用。
* **真实诱骗原话 / 界面文案**：原文未披露一阶段前端引流话术。

#### 阶段 2：诱导进入与释放落地（`PackageInstaller$Session` 绕过受限设置 + 零图标隐藏）

* **行为序列与强迫交互**：
  1. 一阶段投放器 `a2ca87cf` 获取安装权限后，调用 Android 系统 `PackageInstaller$Session` 接口将本二阶段隐身主体（`com.edgelogic.reader`，`targetSdk=34`）释放安装至目标设备。
  2. 借助基于 `Session` 的安装来源链条，样本得以绕过 Android 对普通侧载应用的「受限设置（Restricted Settings）」拦截机制。
  3. 本二阶段主体配置 `Launchers=0`，安装后不在系统桌面生成任何启动图标，隐匿自身存在。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限授权（“不开启则无法工作”阻断引导 + 默认短信/无障碍/通知/VPN 诱导）

* **行为序列与强迫交互**：
  1. 应用启动后在深色 WebView 界面底层展示 `"SMS Access — Required to access this resource"` 授权提示卡片与 `"Continue"` 按钮，并拉起系统弹窗诱导用户将 `BestVPN` 设为默认短信应用（`"Set BestVPN as your default SMS app?"`）。
  2. 同步在系统通知栏顶部持续推送提示卡片 `"Finish setup — BestVPN needs to complete setup to work properly."`，向用户施压要求完成设置。
  3. 进一步结合高仿系统分步图文教学与跨页操作引导，以“如果不开启对应服务应用就无法正常运作”的强迫话术，诱使受害者交出无障碍服务（`AccessibilityService`）、通知使用权（`NotificationListener`）、VPN 服务（`VpnService`）及来电筛选（`Screening an incoming call`）全套控制权。
* **真实诱骗原话 / 界面文案**：

> **【样本 ARSC 混淆键硬编码文案（`r_tnozyuarzstz` 等）】**
> * `"%1$s won't work unless you enable ..."`（除非您启用……，否则 %1$s 将无法正常工作。）
> * `"Screening an incoming call"`（正在筛选来电）
>
> **【本样本实拍界面真实文案（图 1–2：默认短信切换弹窗与顶部催权通知）】**
> * `"SMS Access"` / `"Required to access this resource"`（短信访问权限 / 访问此资源所需）
> * `"Set BestVPN as your default SMS app?"`（将 BestVPN 设为默认短信应用？）
> * `"Finish setup"` / `"BestVPN needs to complete setup to work properly."`（完成设置 / BestVPN 需要完成设置才能正常运行。）

![阶段 3 实景（本机实拍）：深色 WebView 错误页上方显示 "SMS Access / Required to access this resource" 引导卡片，前景弹出系统 "Set BestVPN as your default SMS app?" 默认短信切换请求](../../../../assets/samples/android/4fc57cbb6911_emu_step1.png)

![阶段 3 实景（本机实拍）：通知栏顶部并发弹出 "Finish setup: BestVPN needs to complete setup to work properly." 催权提示，前景维持默认短信应用设置弹窗](../../../../assets/samples/android/4fc57cbb6911_emu_step2.png)

#### 阶段 4：窃密、盗刷与收割（OTP 截获、银行风控来电拦截与网银 WebView 覆盖）

* **行为序列与强迫交互**：
  1. 获权后，恶意程序利用默认短信/短信权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）及通知监听权限，静默截获短信与推送通知中的一次性验证码（OTP），同时读取通讯录（`READ_CONTACTS`）与已安装应用列表（`QUERY_ALL_PACKAGES`）。
  2. 调用来电筛选功能拦截银行风控核验来电，防止受害者接听发卡行或风控中心电话确认异常交易。
  3. 触发 `keyguard_pin_check`、`vpn_service_prepare`、`a11y_global_action`、`a11y_window_content` 与 `webview_js_interface` 等行为原语，对目标网银或金融应用执行 WebView 覆盖攻击与交互劫持，完成盗刷收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳单 DEX 与完整高敏原语命中**：落盘 APK 为未加壳标准结构，包含 1 个明文可读的 `classes.dex`（`1,594,624` 字节），无商业加壳特征（`packer_hits` 为空）。Manifest 明文声明 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 等权限与组件；DEX 字节码直接命中以下关键行为原语：
  * `a11y_global_action`、`a11y_window_content`（无障碍全局操作与窗口内容读取）
  * `keyguard_pin_check`（锁屏 PIN 凭据检测）
  * `vpn_service_prepare`（VPN 流量劫持准备）
  * `webview_js_interface`（WebView JS 注入与覆盖层交互）
* **工业化 `r_<12字符>` ARSC 资源键名混淆**：样本在 `resources.arsc` 中采用 `r_` 前缀加 12 位随机小写字母的混淆命名模式（如 `r_tnozyuarzstz`），隐藏强迫开启权限与来电筛选提示字符串；同日捕获的 `WWVPN` 变种（`99800101` / `4bd98941`）复刻了完全一致的一/二阶段配对逻辑与 `r_<12字符>` 混淆骨架。
* **零桌面图标隐身配置**：`Launchers=0` 去除桌面启动图标，仅通过一阶段 `Session` 释放或系统通知/诱导链路拉起界面，规避用户手动卸载与常规入口排查。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为本地在野捕获单包实样逆向分析档案，关联背景事件：`[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证`）
* **真实下载样本**：
  * 情报来源：`live_malwarebazaar`（首次捕获日期 `2026-12-06`）
  * 完整 SHA-256：`4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BestVPN-SpyRAT-Stage2_4fc57cbb6911_4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BestVPN-SpyRAT-Stage2_4fc57cbb6911f63c.apk`
