# [事件] 奇安信壳封装RTO罚单木马谎称监控网络诱导确认BIND_VPN_SERVICE实施本机中间人窃密与WhatsApp裂变案

* **攻击类型**：Android 银行木马与高危权限诱导 · 伪装交通罚单侧载诱导授予 `BIND_VPN_SERVICE` 流量劫持及自传播
* **活跃时间与地区**：2026 年 1 月 20 日披露（样本加固时间戳为 2025 年 11 月 20 日） · 印度（交通罚单主题，披露分析师亲友亲历感染） · 单例完整逆向取证，失陷后向全通讯录 WhatsApp 联系人自动裂变群发
* **涉事软件与样本**：伪装印度交通违章查询工具 `RTO Challan.apk`；恶意家族 `Trojan.RewardSteal`（`RewardSteal` 银行木马）；加壳特征为奇安信（Qi An Xin / QAX）商业控制流混淆加固；MD5 `e224a14c5892d31de37b58b9e5e9d56e`，SHA-256 `409bdbb06788f9527fd2ad06a2968e280e15673c8b489dea7f158c8f9f64bf38`；核心权限与组件包括 `android.permission.BIND_VPN_SERVICE`、`android.permission.REQUEST_INSTALL_PACKAGES`、`android.net.VpnService` 与 `com.hd.media.InstallerReceiver`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：熟人 WhatsApp 裂变投递伪装交通罚单 APK

* **行为序列与强迫交互**：
  1. 攻击链利用已被攻陷的熟人 WhatsApp 账号，向联系人列表自动群发伪装为印度交通罚单查询工具的 `RTO Challan.apk`。
  2. 样本借商用企业级加固壳加密隐藏核心逻辑，借此规避终端杀软的静态检测，降低受害者防备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：侧载安装与隐蔽持久化驻留

* **行为序列与强迫交互**：
  1. 受害者在手机端手动侧载安装该 APK；应用在清单中注册了系统事件广播接收器 `com.hd.media.InstallerReceiver` 与安装未知包权限，为后续下载安装二阶段载荷与维持驻留奠定基础。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：谎称监控网络诱导确认系统 VPN 连接弹窗

* **行为序列与强迫交互**：
  1. 受害者启动应用后，恶意程序调用 Android 原生 `VpnService` 触发系统级“VPN 连接请求”确认对话框。
  2. 受害者轻信界面借口点击同意后，即在自身设备上赋予木马拦截全部网络流量的本地中间人（MitM）权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 应用请求建立“VPN 连接”，谎称其需要借此监控网络流量状态，诱导受害者点击确认系统 VPN 连接弹窗。

#### 阶段 4：金融流量劫持、账号登出与二阶段 WhatsApp 自动扩散

* **行为序列与强迫交互**：
  1. 本地 VPN 隧道建立后，受害者设备的金融通信流量被导向攻击者，导致网银凭据与双因素认证（2FA）动态码被截取，同时伴随位置信息收集。
  2. 样本同时将受害者从既有账号登出，并借助 `REQUEST_INSTALL_PACKAGES` 与 `InstallerReceiver` 部署二阶段载荷，自动化劫持受害者 WhatsApp 账号向全部联系人继续群发同类木马 APK。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **商用加壳对抗静态分析**：样本反编译后 `classes.dex` 业务逻辑高度缺失，`assets` 目录及 `qaxob` 资源特征证实其滥用奇安信控制流混淆 8.0（版本 `3.1.37`，加固时间 `2025-11-20`）对核心载荷进行加密封装。
* **清单权限异常与核心组件**：尽管代码层加壳，二进制 `AndroidManifest.xml` 仍暴露出与交通罚单工具完全不符的 `BIND_VPN_SERVICE` 与 `REQUEST_INSTALL_PACKAGES` 高危权限组合，并声明 `android.net.VpnService` 及监听系统事件触发二次安装的 `com.hd.media.InstallerReceiver`。
* **高层战术特征归纳**：结合静态清单与沙箱动态行为，该样本核心覆盖**防御规避**（商用加壳混淆）、**命令与控制**（滥用本地 VPN 与加密通道外传数据）及**信息收集**（窃取凭据与设备位置信息）三类高阶攻击意图。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malware Analysis: Deconstructing Packed RTO Challan.apk Abusing BIND_VPN_SERVICE & InstallerReceiver](https://medium.com/@rudrachoudhary65/malware-analysis-deconstructing-rto-challan-apk-355f4e6aa4fc)
