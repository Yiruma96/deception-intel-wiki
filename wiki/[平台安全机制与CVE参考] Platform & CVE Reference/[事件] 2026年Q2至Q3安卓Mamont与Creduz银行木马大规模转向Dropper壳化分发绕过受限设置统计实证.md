# [事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证

* **攻击类型**：高危权限诱导 · 两阶段安卓释放器（`Trojan-Dropper`）壳化分发、会话式安装器（`PackageInstaller$Session`）绕过受限设置（Restricted Settings）与银行木马窃密（`Trojan-Banker`）
* **活跃时间与地区**：2026 年 Q2（2026-08-10 披露）至 2026 年 Q3（2026-11-10 披露），关联在野 Android 15/16 会话投放器实样捕获于 2026-12-06 · 全球范围（俄语、英语、乌兹别克语、巴西葡语等多语区同步活跃）· 定量统计指标（Kaspersky Security Network 遥测）：
  * **2026 Q2**：拦截移动端恶意/广告/潜在威胁攻击 `1,996,823` 次（较 Q1 `2,676,328` 次有所下降）；新发现安卓恶意安装包 `304,128` 个（其中手机银行木马 `93,574` 个、勒索软件 `570` 个）；`Trojan-Banker` 占全部检出恶意应用的 `30.77%`。
  * **2026 Q3**：拦截移动端攻击 `1,668,368` 次；安卓恶意安装包总数反增至 `378,456` 个（其中银行木马达 `119,688` 个）；`Trojan-Banker` 占比升至 `31.63%`，并与 `Trojan-Dropper` 合计占全部被检出恶意应用的一半以上（>50%）；`Trojan-Dropper.AndroidOS.Mamont.am`（`2.72%`）、`Mamont.aq`（`2.03%`）及 `Creduz.t`（`1.30%`）同时跻身 Q3 全球前 20 常见移动恶意软件榜。
* **涉事软件与样本**：
  * 核心恶意家族：`Mamont`（`Trojan-Banker.AndroidOS.Mamont.*`、`Trojan-Dropper.AndroidOS.Mamont.*`）、`Creduz`（`Trojan-Dropper.AndroidOS.Creduz.t` 等高频迭代变种）、`Anatsa`（伪装 Google Play 上的 PDF 阅读器通过假更新加载）、`Cleanova`（基于安装来源 SDK 遥测延迟下发载荷以规避商店审核）
  * 关联本地在野一阶段投放器实样（4 份，均捕获于 2026-12-06，无 `BIND_ACCESSIBILITY_SERVICE` 声明）：
    1. `BestVPN`（`com.nexgen.hub`，`targetSdk=35`，`bestvpn_stage2_np_ext_a2ca87cf4506.apk`，996,443 B）| SHA-256：`a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b`
    2. `GolosRu`（`com.dataflow.tracker`，`targetSdk=35`，`aether_s2_25u5At2fk_799636d72b0b.apk`，108,866 B）| SHA-256：`799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f`
    3. `WWVPN`（`com.dataflow.pro`，`targetSdk=35`，`wwvpn_stage2_np_ext_4bd98941a6fd.apk`，135,504 B）| SHA-256：`4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de`
    4. `Tօ ’ ʏdan arxivi(10).jpeg`（`Evangelion-Dropper-Uzbek`，`run.our.world`，`targetSdk=36`，`Toydan_arxivi_10_EVANGELION_Dropper_a96be0f707bc.apk`，1,508,092 B；证书 `META-INF/ONEDROID.RSA`，主体 `CN=Shenzhen Qingge Technology, O=Shenzhen Qingge Technology, L=Shenzhen, ST=Guangdong, C=CN`）| SHA-256：`a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69`
  * 高危权限与核心组件：`REQUEST_INSTALL_PACKAGES`、`BIND_VPN_SERVICE`、`FOREGROUND_SERVICE_SPECIAL_USE`、`PackageInstaller$Session`（一阶段壳）；无障碍服务、通知监听与短信/控屏权限（二阶段载荷）
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BestVPN-SessionDropper-Stage1_a2ca87cf4506_a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b.zip`（载荷：`.../payloads/BestVPN-SessionDropper-Stage1_a2ca87cf4506cb62.apk`）
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GolosRu-SessionDropper_799636d72b0b_799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f.zip`（载荷：`.../payloads/GolosRu-SessionDropper_799636d72b0b0d09.apk`）
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/WWVPN-SessionDropper-Stage1_4bd98941a6fd_4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de.zip`（载荷：`.../payloads/WWVPN-SessionDropper-Stage1_4bd98941a6fd7e4a.apk`）
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Evangelion-Dropper-Uzbek_a96be0f707bc_a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.zip`（载荷：`.../payloads/Evangelion-Dropper-Uzbek_a96be0f707bcca28.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：壳化打包（Packaging）转向与零无障碍伪装投递

* **行为序列与强迫交互**：
  1. 面对 Android 13–16 受限设置（Restricted Settings）及应用商店自动化审查对单包木马申请无障碍、通知监听权限的严厉封堵，Kaspersky 2026 年 Q2–Q3 统计实证表明：`Mamont` 与高频生成大量新变种测试绕过能力的 `Creduz` 大规模转向“套壳打包（Packaging）”分发，使自身在检测分类上从独立银行木马迁移为 `Trojan-Dropper`（仅 Q3 的 `Mamont.am`/`Mamont.aq` 与 `Creduz.t` 即占据高位流行度）。
  2. 在官方商店侧（2026 Q2 实证），攻击者将恶意加载器伪装为 Google Play 上的 PDF 阅读器或清理工具 `Cleanova` 等良性应用：其中 `Cleanova` 通过采集多种安装来源追踪 SDK 遥测上报 C2，仅当命中特定推广渠道来源时才返回恶意载荷，使应用商店自动化沙箱因来源不匹配而处于休眠态。
  3. 在社交/侧载侧（结合 2026-12 捕获的 `BestVPN`、`WWVPN`、`GolosRu`、`Evangelion` 一阶段实样），外壳包主动剔除 `BIND_ACCESSIBILITY_SERVICE` 清单声明（适配至 `targetSdk=35`/`36`，权限控制在 12 项及以内或仅含 `REQUEST_INSTALL_PACKAGES` 与 `BIND_VPN_SERVICE`），伪装成 VPN 加速器、语音新闻工具或 `.jpeg` 同形字婚礼照片压缩包（`Tօ ’ ʏdan arxivi(10).jpeg`）诱导下载安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段社交聊天引流逐字话术（商店侧载以 PDF 阅读器、清理工具或免费 VPN/相册文件名称作为伪装入口）。

#### 阶段 2：启动伪装“必需更新 / 安装进度”界面诱导触发安装动作

* **行为序列与强迫交互**：
  1. 受害者安装并打开洁净外衣的一阶段 Dropper 或木马化加载器后，应用并不立即暴露银行盗刷或无障碍索权逻辑，而是弹出全屏或模态更新提示（如 Q2 报告中伪装 PDF 阅读器向用户发出虚假更新请求以准备释放 `Anatsa`）。
  2. 在本地留存的俄/英/多语系 Android 15 会话投放器实样（`BestVPN`、`GolosRu`、`WWVPN`）中，应用启动即展示俄英双语或多语言强制更新催促弹窗与百分比进度条，提示“必须更新才可继续使用”，诱导用户点击更新确认按钮。
  3. 在适配 Android 16 的 `Evangelion` 投放器变种中，更新相关的资源文案键名（`available_update`、`update`、`update_app_size`、`update_btn_done` 等）经过加密处理，在运行期动态解密后渲染到界面上，以对抗静态关键字正则扫描。
* **真实诱骗原话 / 界面文案**：

> **【一阶段 Dropper 强制更新与进度条诱导界面文案（本地样本提取）】**
> * `"UPDATE"` / `"ОБНОВИТЬ"`（更新 —— `BestVPN` 一阶段诱导用户点击触发二阶段释放的核心按钮文案）
> * `"To continue using the app, you need..."`（要继续使用本应用，您需要…… —— 强迫更新提示前缀）
> * `"Installing (%1$d%%…)"` / `"Установка (%1$d%%…)"`（正在安装 (%1$d%%…) —— `GolosRu` 与 `WWVPN` 展示的百分比安装进度掩护文案）

#### 阶段 3：诱导放行「允许安装未知应用」并经 `PackageInstaller$Session` 释放二阶段载荷

* **行为序列与强迫交互**：
  1. 当用户点击一阶段界面内的“更新 / 安装”按钮后，若系统尚不允许该外壳安装外部来源应用，Android 系统会弹出安全拦截提示并跳转至「允许安装未知应用（Install unknown apps）」开关页，诱导用户手动打开 `Allow from this source` 完成前置授权（拆盾）。
  2. 获权后，一阶段 Dropper 不直接调用外部浏览器下载链接，而是通过应用内 **`PackageInstaller$Session`** 会话式包安装 API（`Session.commit()`）将内置或解密后的二阶段 APK 提交给系统安装器，弹出常规应用安装确认框诱导用户点击 `Install`。
  3. 凭借会话式包安装器的合法安装来源身份（非直接来自浏览器或即时通讯软件的原始下载文件），新释放落地的二阶段银行木马（如 `Mamont`、`Creduz` 或同源全能无障碍木马主体）得以规避 Android 13–16 受限设置对高敏权限的默认灰化锁死。
* **真实诱骗原话 / 界面文案**：

> **【Android 系统未知来源安装授权与二阶段确认界面文案（同序列真机参照）】**
> * `"For your security, your phone is not allowed to install unknown apps from this source."`（为了您的安全，您的手机不允许安装来自此来源的未知应用。 —— 系统拦截提示，附 `Cancel` 与 `Settings` 引导按钮）
> * `"Allow from this source"`（允许来自此来源 —— 系统设置授权开关项）
> * `"Do you want to install this application?"`（是否要安装此应用？ —— 二阶段载荷安装确认弹窗）

![阶段 3 实景（同序列实机多步界面参照：Crocodilus 两阶段投放器真机 UTG 实拍）：完整展示允许未知来源授权、二阶段安装包确认及落地后诱导开启无障碍服务的交互流](../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 4：二阶段木马解封无障碍与通知监听权限实施银行窃密

* **行为序列与强迫交互**：
  1. 二阶段载荷安装完成后，部分变种会切换/隐藏桌面启动图标（如 `Evangelion` 系列配置双入口及 `hidden_app_name = Chrome` 换标机制，或完全无桌面 Launcher 图标），脱离一阶段马甲独立运行。
  2. 绕过受限设置限制后，二阶段银行木马顺畅拉起无障碍服务（Accessibility）、通知监听（Notification Listener）、设备管理器或 VPN 劫持授权引导，获取屏幕读取、自动点击与短信/验证码拦截能力。
  3. 最终针对移动银行与金融应用实施凭据窃取、交易拦截与资金盗转（Kaspersky 2026 Q2–Q3 统计显示，`Mamont` 多个子变种如 `Mamont.hl`、`Mamont.iv`、`Mamont.lf`、`Mamont.od`、`Mamont.mv` 在实际受攻击银行木马用户中持续占据榜首位置）。
* **真实诱骗原话 / 界面文案**：原文未披露 `Mamont`/`Creduz` 二阶段银行盗刷页面的具体逐字话术（同序列两阶段机制中，二阶段落地后常弹出“应用运行必须授予无障碍权限”引导页，如真机 UTG 参照帧所示 `"Erişilebilirlik İzni Gerekli"`）。

---

### 真实样本静态逆向与代码对抗特征

* **工业化同源 `Android 15/16` 会话投放器结构实证（4 份本地实样对比）**：
  * **清单权限极简与零无障碍声明**：`BestVPN`（`a2ca87cf`）、`GolosRu`（`799636d7`）与 `WWVPN`（`4bd98941`）的 `AndroidManifest.xml` 均仅声明 `12` 项基础权限（含 `BIND_VPN_SERVICE` 与 `FOREGROUND_SERVICE_SPECIAL_USE`，无 `BIND_ACCESSIBILITY_SERVICE` 声明），仅在 DEX 中保留类名引用并集中命中 `package_installer_session`、`vpn_service_prepare` 与 `webview_js_interface`。
  * **同产线共享原生库与 DEX 特征**：`GolosRu`（DEX `74,504` B）与 `WWVPN`（DEX `75,320` B）均搭载双 ABI `libnativelib.so`，与 `BestVPN`（DEX `2,703,292` B、双 ABI `libnativelib.so`）使用一致的 `r_<12位随机字母>` ARSC 资源键名混淆（如 `r_kfhbvhdbxxao`）。
  * **Android 16 多态密文资源与自签名伪装**：`Evangelion-Dropper-Uzbek`（`a96be0f7`，单 `classes.dex` `1,116,720` B，共 142 个 ZIP 条目）清单含 `REQUEST_INSTALL_PACKAGES` 与 `BIND_VPN_SERVICE`、无无障碍权限声明，签名证书为 `META-INF/ONEDROID.RSA`（自签主体 `CN=Shenzhen Qingge Technology, O=Shenzhen Qingge Technology, L=Shenzhen, ST=Guangdong, C=CN`），通过每包独立前缀加密或重命名资源键规避静态明文规则。
* **静态与动态实证边界说明**：上述 4 份本地落盘样本在字节层面均证实了零无障碍权限清单、`REQUEST_INSTALL_PACKAGES` / `PackageInstaller$Session` 投放原语与 `BIND_VPN_SERVICE` 声明；其中 `GolosRu` 与 `WWVPN` 的静态提取表未含外部明文 C2 URL（动态加载或密文配置）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mobile Threat Report for Q3 2026: Surge in Packaged Banking Droppers (Mamont & Creduz) - Securelist](https://securelist.com/malware-report-q3-2026-mobile-statistics/121844)
  * [Q2 2026 Android Threat Landscape: Creduz Iteration and Trojan-Dropper Packaging Shift - Securelist](https://securelist.com/malware-report-q2-2026-mobile-statistics/120948)
* **真实下载样本**：
  * `BestVPN-SessionDropper-Stage1`（MalwareBazaar 2026-12-06，SHA-256：`a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b`）| 本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BestVPN-SessionDropper-Stage1_a2ca87cf4506_a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BestVPN-SessionDropper-Stage1_a2ca87cf4506cb62.apk`
  * `GolosRu-SessionDropper`（MalwareBazaar 2026-12-06，SHA-256：`799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f`）| 本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GolosRu-SessionDropper_799636d72b0b_799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GolosRu-SessionDropper_799636d72b0b0d09.apk`
  * `WWVPN-SessionDropper-Stage1`（MalwareBazaar 2026-12-06，SHA-256：`4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de`）| 本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/WWVPN-SessionDropper-Stage1_4bd98941a6fd_4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/WWVPN-SessionDropper-Stage1_4bd98941a6fd7e4a.apk`
  * `Evangelion-Dropper-Uzbek`（MalwareBazaar 2026-12-06，SHA-256：`a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69`）| 本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Evangelion-Dropper-Uzbek_a96be0f707bc_a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Evangelion-Dropper-Uzbek_a96be0f707bcca28.apk`
