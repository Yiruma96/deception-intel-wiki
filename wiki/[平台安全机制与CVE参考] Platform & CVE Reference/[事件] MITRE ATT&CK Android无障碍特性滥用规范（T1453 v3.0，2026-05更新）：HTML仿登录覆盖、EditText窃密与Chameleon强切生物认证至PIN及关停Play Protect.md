# [事件] MITRE ATT&CK Android无障碍特性滥用规范（T1453 v3.0，2026-05更新）：HTML仿登录覆盖、EditText窃密与Chameleon强切生物认证至PIN及关停Play Protect

* **攻击类型**：Android 无障碍特性滥用、界面覆盖与输入捕获（高层次分类：Collection、Credential Access）
* **活跃时间与地区**：规范创建于 2017-10-25，于 2026-05-12 更新至版本 3.0 · 全球 Android 移动生态 · 无单一涉案金额或独立发案统计
* **涉事软件与样本**：受影响载体为 Android 系统无障碍服务（Accessibility Service），重点波及金融网银、加密钱包、Google Authenticator 及 WhatsApp / WhatsApp Business / Signal 等通讯应用；MITRE 报告列举的代表性恶意家族包括 `Anubis`、`Chameleon`、`CherryBlos`、`Crocodilus`、`DocSwap`、`FluBot`、`GodFather`、`VajraSpy`（无本地样本归档）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱导安装与索取无障碍权限

* **行为序列与强迫交互**：
  1. 攻击者通过可疑短信、邮件链接或伪装合法应用（甚至潜伏于 Google Play Store 的非良性应用）诱导受害者下载安装恶意软件。
  2. 应用运行后诱导用户在系统设置中为其开启本用于辅助残障人士的 Android 无障碍服务权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借无障碍自动化提权、认证降级与防护关停

* **行为序列与强迫交互**：
  1. 获权后，恶意服务在用户不知情的情况下自动执行屏幕点击与系统配置修改。
  2. 以 `Chameleon` 为例，恶意软件利用无障碍权限将设备生物识别强制切换为 PIN 认证、自动批复额外高危权限、关停 Google Play Protect，并与 `Anubis`、`GodFather` 一样主动阻断系统卸载操作以固化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：监控目标启动并实施 HTML 覆盖或输入捕获

* **行为序列与强迫交互**：
  1. 无障碍服务持续监控全局界面事件与特定敏感应用（如加密钱包）的启动状态。
  2. 攻击者采用两类核心窃密交互：一是在目标应用上方叠加高仿合法登录界面的 HTML 对象诱骗用户输入账号密码；二是充当按键记录器，实时监听 `EditText` 文本输入字段变化并捕获屏幕显示的钱包密钥等元素。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：回传敏感凭据与自动化横向传播

* **行为序列与强迫交互**：
  1. 窃取的登录凭据、钱包密钥、Google Authenticator 一次性口令及 WhatsApp / Signal 通信内容被回传至攻击者或 C2 服务器。
  2. 部分家族（如 `FluBot`）进一步滥用自动化权限发送恶意短信，扩大感染范围。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Abuse Accessibility Features, Technique T1453 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1453)
