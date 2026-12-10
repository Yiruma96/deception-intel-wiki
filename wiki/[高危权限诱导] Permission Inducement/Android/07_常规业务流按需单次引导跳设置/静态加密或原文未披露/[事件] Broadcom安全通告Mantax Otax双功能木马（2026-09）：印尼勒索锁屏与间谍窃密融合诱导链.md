# [事件] Broadcom安全通告Mantax Otax双功能木马（2026-09）：印尼勒索锁屏与间谍窃密融合诱导链

* **攻击类型**：高危权限诱导（Android 第三方仓库侧载诱导、请求设备管理员权限与无障碍服务接管）/ 间谍窃密与文件加密勒索双功能融合木马
* **活跃时间与地区**：2026 年 9 月 10 日（Broadcom 安全中心依据 Zimperium 研究发布防护通告） · 印度尼西亚（源自印尼威胁团伙，定向针对当地 Android 用户） · 原文未披露具体感染数量或赎金金额
* **涉事软件与样本**：
  * **恶意家族**：**Mantax Otax**
  * **投递载体**：经由第三方文件存储库（third-party file repositories）分发诱导手动安装的 Android 恶意安装包
  * **高危权限**：设备管理员权限（Device Administrator rights）、无障碍服务权限（Accessibility Service permissions）
  * **目标应用与窃密对象**：屏幕活动捕获、一次性验证码（OTP）、锁屏凭据、WhatsApp 与 Telegram 聊天记录；旧版 Android 系统上的用户本地存储文件
  * **安全厂商检出特征（Symantec）**：移动端检测为 `Android.Reputation.2`、`AppRisk:Generisk`；Web 侧通过 WebPulse 覆盖已观测恶意域名与 IP

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方文件存储库侧载投递与手动安装诱骗

* **行为序列与强迫交互**：
  1. 位于印度尼西亚的威胁团伙将兼有侵入式间谍窃密组件与文件加密能力的双功能恶意负载 **Mantax Otax** 托管于第三方文件存储库。
  2. 诱骗当地 Android 用户脱离官方应用商店，从第三方文件库下载并手动安装该恶意应用程序。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导授予设备管理员与无障碍服务高敏权限

* **行为序列与强迫交互**：
  1. 恶意软件安装并首次启动执行后，向受害者请求授予 **设备管理员权限（device administrator rights）** 与 **无障碍服务权限（accessibility service permissions）**。
  2. 一旦受害者批准这两项权限，攻击者即获得对受感染手机的完全控制权，并可阻止受害者轻易撤销权限或清除应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：屏幕捕获、OTP/锁屏凭据截获与即时通讯聊天记录外泄

* **行为序列与强迫交互**：
  1. 依托所获设备控制与无障碍权限，Mantax Otax 在后台持续捕获受害者设备屏幕活动（screen activity）。
  2. 木马同步拦截一次性验证码（OTP）、窃取设备锁屏凭据（lock screen credentials），并从 **WhatsApp** 和 **Telegram** 等即时通讯应用中外泄用户聊天记录（chat logs）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：旧版 Android 存储加密与嵌入式消息界面实时勒索

* **行为序列与强迫交互**：
  1. 若受害设备运行较旧版本的 Android 系统（older Android builds），Mantax Otax 会对用户本地存储文件实施加密。
  2. 加密完成后，木马通过内嵌的消息交互界面（embedded messaging interface）直接发起实时敲诈勒索（live extortion），迫使受害者与操作员沟通赎金事宜。
* **真实诱骗原话 / 界面文案**：原文未披露嵌入消息界面中的具体勒索文本原话。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mantax Otax Android Malware - Broadcom Inc.](https://www.broadcom.com/support/security-center/protection-bulletin/mantax-otax-android-malware)
