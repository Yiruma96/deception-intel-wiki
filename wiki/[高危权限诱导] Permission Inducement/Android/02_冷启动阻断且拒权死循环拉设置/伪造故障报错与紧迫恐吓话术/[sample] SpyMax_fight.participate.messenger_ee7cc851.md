# [sample] SpyMax「fotos」仿更新诱导与国产 ROM 权限适配远控样本（ee7cc851）

* **攻击类型**：高危权限诱导 · 假冒相机/更新界面诱导与国产 ROM 权限适配窃密木马
* **活跃时间与地区**：2025-02 · 英文/西葡语诱饵界面在野捕获（具体感染量与波及区域未披露）
* **涉事软件与样本**：宣称应用名 `fotos`（动态首屏默认显示 `App Name`）· 包名 `fight.participate.messenger` · 恶意家族 **SpyMax / CraxsRAT** · SDK 范围 `minSdk=21` 至 `targetSdk=29` · 归档关联签名证书 `CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国` · 归档关联国产厂商权限 `OPPO_COMPONENT_SAFE`、`OPLUS_COMPONENT_SAFE` 及常规权限 `SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES` · SHA-256 `ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae`（本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_ee7cc851be4c_ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_ee7cc851be4cad81.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿更新诱饵首页展示与安装触发

* **行为序列与强迫交互**：
  1. 样本以 `fotos`（照片）与 `fight.participate.messenger` 为外壳，冷启动后在全屏深色页面顶部显示相机图标。
  2. 页面中部以未替换占位名 `"App Name"` 与 `"New update available"` 提示存在可用更新，底部提供单一蓝色圆角 `"install"` 按钮及 `"© 2023 App Name. All rights reserved."` 伪版权声明，无取消或跳过选项，诱导用户点击更新。
* **真实诱骗原话 / 界面文案**：

> **【仿更新诱饵页面原文】**
> * `"App Name"`
> * `"New update available"`（有新版本可用）
> * `"install"`（安装）
> * `"© 2023 App Name. All rights reserved."`（© 2023 App Name 保留所有权利）

![阶段 1 实景（本机实拍）：SpyMax 样本（ee7cc851be4c）冷启动深色仿更新页面，显示相机图标、“App Name”、“New update available”、蓝色“install”按钮及“© 2023 App Name. All rights reserved.”](../../../../assets/samples/android/ee7cc851be4c_emu_step1.png)

#### 阶段 2：单步借口引导跳转系统无障碍授权

* **行为序列与强迫交互**：
  1. 样本采用无跳过出口的单步显性借口引导结构，诱导用户点击正向按钮后跳转至系统「无障碍」设置列表（`Accessibility`），定位其声明的匿名无障碍服务开关。
  2. 在系统触发高危完全控制确认框（`Allow ... to have full control of your device?`）时，若用户未完成授权或拒绝返回，则反复重弹诱导界面直至用户点选允许完全控制设备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内补充弹窗文本（系统层确认框文案以同序列系统机制图呈示）。

![阶段 2 机制参照（同序列系统界面）：Android 系统无障碍设置列表、“Use ...”详情开关页与“Allow ... to have full control of your device?”终态确认框交互流转参照](../../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

#### 阶段 3：设备管理抹机、本地 VPN 阻断与隐藏虚拟屏远控

* **行为序列与强迫交互**：
  1. 结合历史逆向归档特征，该类 `SpyMax` 构建物除激活匿名无障碍服务与匿名 `VpnService`、设备管理员组件外，还显式申请国产 ROM 组件放行权限 `OPPO_COMPONENT_SAFE` 与 `OPLUS_COMPONENT_SAFE`，用于适配 OPPO/OnePlus/Realme 机型的权限与自启动管控。
  2. 获权后依托 `VirtualDisplay`、`MediaProjection` 录屏及无障碍手势/节点操控接口实施后台隐藏操盘，同时具备通过 `VpnService` 阻断安全软件联网及通过设备管理器锁定设备或恢复出厂抹机（`device_admin_lock`、`device_admin_wipe`）的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **压缩方法对抗与静态解析边界**：样本落盘体积为 `14,074,566` 字节，内部包含 `89` 个 ZIP 条目并列出 `classes.dex`、`classes2.dex`、`classes3.dex`、`classes4.dex` 共 `4` 个 DEX 文件，未见 `.so` 原生库或 HTML 资产；由于归档条目使用了常规静态解析工具不支持的压缩方法（`That compression method is not supported`），未做特定修复解压前，`AndroidManifest.xml`、签名证书与明文字符串无法直接通过标准静态解析器读取。
* **历史逆向特征记录**：样本档案登记其 `minSdk=21`、`targetSdk=29`，使用南京 NP 管理器公开签名证书（`CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`），显式声明国产厂商权限 `OPPO_COMPONENT_SAFE`、`OPLUS_COMPONENT_SAFE` 及 `SYSTEM_ALERT_WINDOW` / `REQUEST_INSTALL_PACKAGES`，并关联 `14` 项高危 API 能力：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`device_admin_lock`、`device_admin_wipe`、`dynamic_dex_loader`、`keyguard_pin_check`、`mediaprojection_capture`、`type_accessibility_overlay`、`virtual_display`、`vpn_service_prepare`、`webview_js_interface`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地实采恶意样本逆向归档与动态运行的独立样本档案，未关联外部公开网页报告。
* **真实下载样本**：
  * 来源样本池：本地实测在野归档样本（`2025-02-09`）
  * 完整 SHA-256：`ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae`
  * 本地归档路径：
    * [SpyMax_ee7cc851be4cad81.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_ee7cc851be4cad81.apk)（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_ee7cc851be4cad81.apk`）
    * [SpyMax_ee7cc851be4c_ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_ee7cc851be4c_ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae.zip)（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_ee7cc851be4c_ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae.zip`）
