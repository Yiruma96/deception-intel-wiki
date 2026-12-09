# [sample] Android 15（SDK 35）俄语 GolosRu 零无障碍投放器实样（`com.dataflow.tracker` / `799636d7`）

* **攻击类型**：高危权限诱导 · Android 两阶段零无障碍会话投放器（Stage-1 Dropper）与 `VpnService` 流量劫持诱导
* **活跃时间与地区**：2026-12-06（MalwareBazaar 实时捕获 `aether_s2_25u5At2fk_799636d72b0b.apk`）· 主要面向俄语区 Android 15 用户 · 样本大小 `108,866` 字节
* **涉事软件与样本**：
  * **伪装应用与包名**：`GolosRu`（俄语新闻/语音客户端马甲，包名 `com.dataflow.tracker`，`targetSdk=35`）
  * **恶意家族**：`GolosRu-SessionDropper`（与同日捕获的 `BestVPN` 一阶段 `a2ca87cf` 及 `WWVPN` `4bd98941` 属同源产线）
  * **高危组件与权限**：`AndroidManifest.xml` 实测声明 12 项权限（原始摘要曾记作 11 项）；无 `BIND_ACCESSIBILITY_SERVICE` 权限与无障碍服务绑定声明（`a11y=0`）；包含 `VpnService`（`vpn=1`），DEX 命中 `package_installer_session`、`vpn_service_prepare` 与 `webview_js_interface`
  * **原生库与混淆特征**：双 ABI 原生库 `libnativelib.so`；`r_<12字符>` 键名混淆 ARSC 模板（如 `r_kfhbvhdbxxao`）
  * **SHA-256**：`799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GolosRu-SessionDropper_799636d72b0b_799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GolosRu-SessionDropper_799636d72b0b0d09.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：俄语媒体/语音应用伪装与侧载投递

* **行为序列与强迫交互**：
  1. 攻击者将极简一阶段释放器伪装为俄语新闻或语音客户端 `GolosRu`，通过外部渠道诱导受害者下载侧载安装包 `aether_s2_25u5At2fk_799636d72b0b.apk`。
  2. 为规避 Android 13–15 针对高危权限的“受限设置（Restricted Settings）”拦截，一阶段应用在清单中刻意保持零无障碍声明（未申请 `BIND_ACCESSIBILITY_SERVICE`），仅保留极简基础权限以顺利完成初次安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导放行「允许安装未知应用」并展示假安装进度

* **行为序列与强迫交互**：
  1. 应用启动后，以软件初始化或组件更新为名展示百分比安装进度提示界面，触发系统未知来源应用安装拦截提示后，引导用户跳转至系统设置 `Install unknown apps` 页面并手动开启 `Allow from this source` 开关。
  2. 获得安装源放行后，释放器调用 `PackageInstaller$Session` 接口向系统提交二阶段远控木马安装包并弹出系统安装确认框。
* **真实诱骗原话 / 界面文案**：

> **【原文转述及逆向记录界面文案】**
> * ARSC 混淆键 `r_kfhbvhdbxxao` 对应的安装进度提示模板：`Installing (%1$d%%...)`（正在安装 (%1$d%%...)）
> * 以假安装进度条掩护后台 `PackageInstaller$Session` 释放二阶段载荷（注：静态字节提取未见硬编码明文 URL 或独立字符串表佐证，该模板来自上游结构逆向记录）。

![阶段 2 实景（同机制系统界面参照）：前 4 帧展示 Android 系统拦截未知来源安装后诱导跳转「Install unknown apps」开启「Allow from this source」开关并弹出「Do you want to install this application?」确认安装页的完整流程](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：同步诱导开启 VpnService 服务

* **行为序列与强迫交互**：
  1. 在安装释放流程前后，样本调用 `vpn_service_prepare` 触发 Android 系统 `VpnService` 授权弹窗，诱导用户授予 VPN 网络通道控制权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：释放二阶段高权主体与流量劫持

* **行为序列与强迫交互**：
  1. 借助 `PackageInstaller$Session` 完成二阶段高权限远控主体部署，绕过单包高危权限直接侧载时的系统限制。
  2. 配合已获取的 `VpnService` 与 `webview_js_interface` 能力开展后续流量劫持与网页交互控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简 DEX 体量与原生库结构**：
  * 样本单 `classes.dex` 实测仅 `74,504` 字节，内置双 ABI 原生动态库 `libnativelib.so`，未命中商用加壳器特征，静态字符串提取未发现硬编码 URL。
* **零无障碍声明边界与高敏原语**：
  * `AndroidManifest.xml` 实测包含 12 项权限，未声明 `BIND_ACCESSIBILITY_SERVICE` 及任何无障碍 `<service>` 组件（DEX 命中词中仅出现 `AccessibilityService` 类名引用，不构成无障碍服务注册）。
  * DEX 核心高敏接口命中 `package_installer_session`、`vpn_service_prepare` 与 `webview_js_interface`。
* **同源多马甲工厂化模板**：
  * 包名 `com.dataflow.tracker` 与同日捕获的 `WWVPN`（`com.dataflow.pro`）及 `BestVPN`（`a2ca87cf`）共用 `targetSdk=35`、`VpnService` + `PackageInstaller$Session` 释放器架构，且统一采用 `r_<12字符>` 规则混淆 ARSC 资源键名。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于 MalwareBazaar 实时捕获单包实样逆向分析；关联统计事件档案见同目录 `[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md`）
* **真实下载样本**：
  * SHA-256：`799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GolosRu-SessionDropper_799636d72b0b_799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GolosRu-SessionDropper_799636d72b0b0d09.apk`
