# [sample] Cerberus 土耳其语通知诱饵 Bildirim 实样（免悬浮窗无障碍覆盖层 · NFC-HCE 中继 · 卡巴斯基反杀软探测）

* **攻击类型**：密码框诱导（Android 无障碍通道免悬浮窗覆盖层 `TYPE_ACCESSIBILITY_OVERLAY` + NFC-HCE 银行卡中继 + 通知监听与锁屏 PIN 窃密）
* **活跃时间与地区**：2023 年 8 月 4 日首次捕获归档（MalwareBazaar 活跃样本） · 土耳其（土耳其语诱饵名称 `Bildirim`，意为「通知」） · 集成多资产混杂伪装与杀软网络探测的高阶演化变种
* **涉事软件与样本**：伪装应用名 `Bildirim` · 42 字符超长随机包名 `esoskilaxwlipldf.zxexxdgcajlmfpewlufaqqxb.xif`（`minSdk=20` / `targetSdk=29`，文件大小 `2,674,077` 字节） · 签名证书（泄露 AOSP 测试密钥）：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` · 恶意家族：`Cerberus` · 核心组件：主活动 `...hxodgpdcddggbmaayumhd.qbd`、无障碍服务 `...hxodgpdcddggbmaayumhd.wjpziedbq`（label=`Bildirim`，绑定 `res/xml/bdxeqcxpaphfi.xml`）、通知监听服务 `...hxodgpdcddggbmaayumhd.dxiebvrpnv`（label=`trksvz`）、设备管理器 `...hxodgpdcddggbmaayumhd.jzuui`（绑定 `res/xml/oaommvgkdugwmj.xml`） · 反杀软探测端点：`https://ds.kaspersky.com:443` · 高危权限（Manifest 声明核心 19 项，扩展声明共 29 项）：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`PERFORM_GLOBAL_ACTION`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`RECORD_AUDIO`、`USE_FULL_SCREEN_INTENT`、`REQUEST_DELETE_PACKAGES`、`DISABLE_KEYGUARD`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`RECEIVE_BOOT_COMPLETED`、`QUICKBOOT_POWERON` · 实样 SHA-256：`fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094` · 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Cerberus_fe329c93c8a90149.apk`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Cerberus_fe329c93c8a9_fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：土耳其语「通知」工具伪装与多应用混杂资产落地

* **行为序列与强迫交互**：
  1. 攻击者将木马桌面名称与无障碍服务名称均设为土耳其语常用系统词汇 `Bildirim`（「通知」），搭配 42 字符超长随机包名 `esoskilaxwlipldf.zxexxdgcajlmfpewlufaqqxb.xif` 与泄露的 AOSP 测试证书签名，通过侧载途径诱导土耳其语用户安装。
  2. 安装包 `assets/` 目录中混杂了大量无关良性及金融类掩护资产（包括俄语用户协议 `assets/offer.html`、`assets/privacy_policy.html`、仿制银行申请流程 JSON `assets/demo_*.json`、VPN/安全扫描配置 JSON `assets/feed-ams-*.json`、ELF 可执行体 `assets/nopie_openvpn.arm64-v8a` / `assets/pie_openvpn.x86_64` 以及 Avast 特征字典碎片 `assets/db_elfa.map`），核心恶意二阶段载荷则加密存储于 `assets/db_dex.nmp`（`29,328` 字节）等自定义资产中，在运行期通过 `DexClassLoader` 动态解密加载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术，应用在前端以 `Bildirim` 名称伪装为消息通知辅助工具。

#### 阶段 2：诱导授予无障碍服务、通知监听与设备管理器权限

* **行为序列与强迫交互**：
  1. 侧载安装后，样本引导受害者依次开启无障碍服务 `Bildirim`（`wjpziedbq`，绑定 `res/xml/bdxeqcxpaphfi.xml`，开启 `canRetrieveWindowContent="true"`）、设备管理器（`jzuui`，拥有 `force-lock` 与 `wipe-data` 策略）以及系统通知监听服务（`dxiebvrpnv`，标签 `trksvz`，绑定 `BIND_NOTIFICATION_LISTENER_SERVICE`）。
  2. 值得注意的是，该样本在 Manifest 中**完全未申请 `SYSTEM_ALERT_WINDOW` 悬浮窗权限**，而是直接规划在获取无障碍权限后利用无障碍特权通道绘制免授权覆盖层，从而绕开针对悬浮窗权限的常规预警。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段独立弹窗话术，系统无障碍服务列表项显示服务名称为 `"Bildirim"`（通知）。

![阶段 2 实景（同序列机制参照）：诱导用户跳转 Android Accessibility 服务列表并弹出系统「Allow ... to have full control of your device?」完整控制权授权弹窗（图中为同序列参照样本实拍：Protezione Cliente 引导授权流转过程）](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：反杀软环境探测与 `TYPE_ACCESSIBILITY_OVERLAY` 网银覆盖窃密

* **行为序列与强迫交互**：
  1. 样本在运行期内置硬编码探测端点 `https://ds.kaspersky.com:443`，用于侦测终端所在网络环境及是否部署卡巴斯基等安全软件或分析拦截环境，实现防查杀与对抗规避。
  2. 当无障碍服务侦测到目标银行或支付应用切入前台时，样本不依赖 `SYSTEM_ALERT_WINDOW`，而是直接调用无障碍窗口类型 `TYPE_ACCESSIBILITY_OVERLAY` 在合法网银界面上方静默叠加高仿登录或 PIN 码验证覆盖层，窃取受害者的网银账号密码与交易口令。
* **真实诱骗原话 / 界面文案**：原文未披露远端下发银行覆盖层的具体文本内容。

![阶段 3 实景（同序列机制参照）：侦测目标金融应用切入前台后瞬时压栈注入全屏 WebView 登录覆盖层表单（图中为另一样本实拍：Hey, Login Now / Employee ID / Next / Forgot password? 交互流转参照）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：NFC-HCE 卡片中继、锁屏 PIN 探测与短信/通知全量收割

* **行为序列与强迫交互**：
  1. 除常规 WebView 账密窃密外，该样本 DEX 内直接集成 `HostApduService`（`nfc_host_apdu`）银行卡非接触式 NFC 读卡与 APDU 中继能力，并配合 `KeyguardManager`（`keyguard_pin_check`）探测设备锁屏 PIN 状态。
  2. 结合通知监听服务（`dxiebvrpnv`）与短信收发/联系人/录音权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`），样本在盗取账密、银行卡详情、NFC 卡片数据与动态验证码后统一回传至攻击者服务端完成资金盗刷。

![阶段 4 实景（同序列机制参照）：移动网银木马二阶段银行卡号与 CVV 核验 WebView 覆盖层（图中为同序列参照样本实拍：Enter card details / 卡组织图标 / Card number 输入框 / Continue 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **免悬浮窗高优先级覆盖 + NFC-HCE 叠加演进**：在未加壳标准外层 DEX（1 个 `classes.dex`，`2,381,172` 字节）与明文 Manifest（29 项权限，未申领 `SYSTEM_ALERT_WINDOW`）内同时命中 `TYPE_ACCESSIBILITY_OVERLAY`、`HostApduService`、`KeyguardManager`、`DexClassLoader` 与 `PERFORM_GLOBAL_ACTION`。
* **反杀软探针与隐蔽载荷封装**：DEX 中硬编码 `https://ds.kaspersky.com:443` 探测安全厂商连接状态；`assets/` 内混杂大量良性应用业务 JSON/HTML/OpenVPN 二进制文件干扰静态特征分布，并将加密二阶段载荷置于 `assets/db_dex.nmp` 与 `assets/USQ.json` 中。
* **核心 XML 权限配置**：

```xml
<!-- res/xml/bdxeqcxpaphfi.xml (AccessibilityService 配置) -->
<accessibility-service xmlns:android="http://schemas.android.com/apk/res/android"
    android:accessibilityEventTypes="0x00000820"
    android:accessibilityFlags="0x00000013"
    android:canRetrieveWindowContent="true" />

<!-- res/xml/oaommvgkdugwmj.xml (DeviceAdmin 配置) -->
<device-admin xmlns:android="http://schemas.android.com/apk/res/android">
  <uses-policies>
    <force-lock/>
    <wipe-data/>
  </uses-policies>
</device-admin>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本档案基于本地永久留存实样与静态逆向取证构建；关联事件档案参见 [Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导]%20Credential%20Phishing/[事件]%20Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md)）。
* **真实下载样本**：
  * 来源池：`live_malwarebazaar`
  * 实样 SHA-256：`fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094`
  * 样本总库路径（APK）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Cerberus_fe329c93c8a90149.apk`
  * 样本总库路径（ZIP 归档，解压密码 `infected`）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Cerberus_fe329c93c8a9_fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094.zip`
  * 本地语料解包路径：[fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fe329c93c8a90149/fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094.apk)
