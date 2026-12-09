# [sample] BTMob 伪装影视应用 Cine TV 诱导开启无障碍与内存加载样本（net.logic.manager / bbc1809a）

* **攻击类型**：高危权限诱导 · 假流媒体应用强绑无障碍服务、VPN 流量拦截与屏幕共享窃密（Android BTMob RAT）
* **活跃时间与地区**：2026-12-02 在野捕获（MalwareBazaar 收录） · 面向流媒体与免费影视下载群体 · 单包实测在野样本
* **涉事软件与样本**：
  * **伪装应用与包名**：`Cine TV`（包名 `net.logic.manager`，`minSdk=14` / `targetSdk=34`，适配 Android 14，安装包体积 `9.60 MB`）
  * **恶意家族**：`BTMob`（`BTMobRat`）
  * **签名证书**：伪造 AOSP 通用测试证书（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`）
  * **高危组件与权限**：无障碍服务 `net.logic.manager.tangentghbrhibhgopr`（`BIND_ACCESSIBILITY_SERVICE`）、VPN 组件 `DomainBlockerVpnService`、`SYSTEM_ALERT_WINDOW`、`FOREGROUND_SERVICE_MEDIA_PROJECTION`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`CAMERA` 等（清单共声明 19–21 项权限）
  * **SHA-256**：`bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMob_bbc1809a19283824.apk`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMob_bbc1809a1928_bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：流媒体应用伪装分发与多入口启动

* **行为序列与强迫交互**：
  1. 攻击者将木马打包为免费影视播放器 `Cine TV`（包名 `net.logic.manager`），并在包内夹带 20 份音视频开源许可证文本（`license_x264.txt`、`license_x265.txt`、`license_libvidstab.txt` 等），将安装包体积膨胀至 9.60 MB 以模仿真实多媒体播放器。
  2. 应用在清单中注册 4 个 Launcher 入口，受害者安装并启动应用后，外层界面以影视播放或影音优化等常规功能为掩护推进后续权限申请。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：功能强绑诱导开启无障碍服务（`AccessibilityService`）

* **行为序列与强迫交互**：
  1. 应用启动后以解锁核心影音播放或优化功能为前提，向受害者弹出阻断式提示，引导其点击跳转至 Android 系统「Accessibility（无障碍）」设置列表。
  2. 受害者在已下载应用列表中定位随机命名的无障碍服务 `net.logic.manager.tangentghbrhibhgopr`（同序列影音类样本亦常伪装为视频优化服务），随后触发系统级无障碍完全控制授权弹窗。若用户拒绝开启，应用通过阻断回弹继续施压直至用户完成授权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档未提取本包独有的弹窗逐字文本；在同类影音功能强绑无障碍序列（真机 UTG 参照）中，恶意应用常弹出 `"Attention: To continue watching the video on your phone, you must enable Streaming Video Optimization (SVO), select it in the menu and turn it on!"`（注意：要在手机上继续观看视频，您必须启用流媒体视频优化服务，请在菜单中选择并开启！）诱导受害者前往系统无障碍列表手动授权。

![阶段 2 实景（同序列真实系统权限流转参照）：以继续观看视频为由弹出阻断提示框，引导跳转 Android 无障碍设置列表并弹出完全控制授权弹窗，拒绝后反复重弹施压](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

#### 阶段 3：四重控制面权限收敛与隐蔽通信拦截

* **行为序列与强迫交互**：
  1. 在取得 `BIND_ACCESSIBILITY_SERVICE` 权限后，样本进一步联动清单声明的 `SYSTEM_ALERT_WINDOW`（悬浮窗覆盖）、`FOREGROUND_SERVICE_MEDIA_PROJECTION`（前台屏幕录制与实时投屏捕获）、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（保活防杀）以及 `CAMERA`。
  2. 同时注册 `DomainBlockerVpnService` 本地 VPN 服务，用于拦截网络流量或阻断安全厂商域名与告警通信，为后台持续控屏制造隔离环境。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：内存解密加载远控核心与凭据窃取

* **行为序列与强迫交互**：
  1. 样本外层 DEX 体积极小（实测未加壳主 DEX 仅 5,156 字节），在运行期调用 `InMemoryDexClassLoader`（`inmemory_dex_loader`）及动态 DEX 加载接口，直接在内存中解密并加载真实的 BTMob 远控、屏幕监控与银行/钱包界面劫持逻辑。
  2. 结合包内预置的 9 份 HTML/JS 本地网页资产与悬浮窗权限，恶意核心可针对网银或加密钱包应用实施界面覆盖与实时屏幕窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳极简主 DEX + 内存动态加载（`InMemoryDexClassLoader`）**：
  * 磁盘二进制核验确认该 APK 未经商用加壳器加壳，仅包含 1 个主 DEX 文件（`5,156` 字节），静态字节命中 `dynamic_dex_loader` 与 `inmemory_dex_loader`，核心远控业务逻辑并不直接暴露在磁盘 DEX 明文中。
* **开源多媒体许可膨胀伪装与多入口隐藏**：
  * APK 总体积达 `9.60 MB`，内含 `license_x264.txt`、`license_x265.txt`、`license_libvidstab.txt` 等 20 份 FFmpeg/编解码器开源许可证文件、9 份内嵌 HTML/JS 资产，并配置了 4 个 Launcher 入口。
* **高危清单组件与通用调试签名特征**：
  * `AndroidManifest.xml` 明文适配 `minSdk=14 -> targetSdk=34`（Android 14），明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`FOREGROUND_SERVICE_MEDIA_PROJECTION`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`CAMERA`、随机化无障碍服务类名 `net.logic.manager.tangentghbrhibhgopr` 与 `DomainBlockerVpnService`。
  * 签名证书直接沿用 AOSP 公开测试调试身份（`CN=Android, OU=Android, O=Android, Email=android@android.com`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为在野单包实样逆向归档，归属事件主线：[BTMOB RAT 借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包](<./[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包.md>)）。
* **真实下载样本**：
  * 来源：MalwareBazaar 在野样本库（2026-12-02 收录）
  * 完整 SHA-256：`bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMob_bbc1809a19283824.apk`
  * 样本总库加密原始包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMob_bbc1809a1928_bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.zip`
  * 本地关联样本路径：[bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bbc1809a19283824/bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.apk)
