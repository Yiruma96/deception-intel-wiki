# [事件] Android SpyNote两阶段无障碍自动授权与假银行应用诱导（Pradeo）

* **攻击类型**：高危权限诱导 · 滥用无障碍服务自动授权 + 两阶段银行木马诱导侧载（无障碍屏幕感知与自动点击、假冒银行应用、击键记录及 2FA 拦截）
* **活跃时间与地区**：2021 年首次在暗网兜售 → 2022 年源码泄露后衍生大量变种 → 2023 年 6 月起出现针对银行应用的新一波感染潮 → 2023-10-05 Pradeo 披露 · 英国、德国、印度、美洲地区（银行目标）及日本（公共服务伪装目标） · 未披露具体感染设备数量或涉案金额
* **涉事软件与样本**：恶意家族为 **SpyNote**（Android 间谍软件/银行木马变种）；明确针对的金融机构包括 **HSBC**（汇丰银行）、**Deutsche Bank**（德意志银行）、**Kotak Bank**、**BurlaNubank** 及 **Bank of America**（美国银行）；日本定向攻击中伪装为电力或自来水供应商（`fournisseurs d'électricité ou d'eau`）；报告未披露具体 APK 包名、域名或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：短信钓鱼引流与公共服务紧迫感诱骗

* **行为序列与强迫交互**：
  1. 攻击者通过电子邮件钓鱼（phishing）或短信钓鱼（smishing）活动分发携带 SpyNote 新变种的恶意链接或安装包。
  2. 在针对日本用户的定向攻击中，攻击者冒充电力或自来水等关键公共服务运营方（opérateurs de services essentiels），制造紧迫感促使受害者立即点击并安装应用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者冒充电力或自来水供应商，利用重要公共服务机构制造紧迫感以促使受害者立即行动（原文："se faisant passer pour des fournisseurs d'électricité ou d'eau. L'utilisation d'organisations vitales crée un sentiment d'urgence chez la victime et l'incite à agir immédiatement"）。

#### 阶段 2：安装落地与无障碍服务自动批量授全权

* **行为序列与强迫交互**：
  1. 受害者安装 SpyNote 应用并被诱导授予其 Android **无障碍服务（Accessibility Services）**权限。
  2. 获取无障碍权限后，SpyNote 实时监控屏幕显示内容并执行自动化恶意操作，利用无障碍点击功能**自动同意其他高危系统权限弹窗**。
  3. 借此自动授权链，攻击者全面接管设备敏感数据权限，包括：**用户短信（SMS）、通话记录、通讯录联系人、GPS 定位、本地文件、照片、摄像头与麦克风**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：枚举已装应用列表并诱导安装假银行客户端（两阶段攻击核心）

* **行为序列与强迫交互**：
  1. 进入两阶段攻击的第二阶段：SpyNote 读取并访问受害者设备上**已安装的应用程序列表**，精准识别受害者实际使用的银行应用（如 HSBC、Deutsche Bank、Kotak Bank、BurlaNubank、Bank of America）。
  2. SpyNote 随后在端侧向受害者发出提示，**诱导其安装对应银行应用的伪造（假冒）版本**，以取代或覆盖受害者的真实银行交互入口。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * SpyNote 读取已安装应用列表后，提示并引导用户安装其正在使用的银行应用的虚假版本（原文："il accède à la liste des applications installées et invite l’utilisateur à installer une fausse version de l'application bancaire qu'il utilise"）。

#### 阶段 4：击键记录、全渠道 2FA 拦截与对抗逃逸变现

* **行为序列与强迫交互**：
  1. 受害者在假银行应用内操作时，SpyNote 运用**击键记录（keylogging）**技术窃取用户的银行登录凭据与敏感输入。
  2. 针对银行用于确认金融交易的强客户认证（2FA），由于攻击者已完全控制受感染设备，SpyNote 能够直接拦截通过**身份验证器应用（authenticator app）、短信（SMS）或电子邮件**发送/生成的安全验证码，从而绕过双因素认证完成盗转。
  3. 为对抗安全分析与终端检测，SpyNote 采用**代码混淆（obscurcissement）、垃圾代码填充（junk code）以及反模拟器检测（contrôles anti-émulateurs）**阻止样本在沙箱或模拟器中运行分析。
  4. 窃取的银行凭据与个人信息最终在暗网被打包变现，或直接被用于实施银行金融欺诈。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Pradeo (2023-10-05) — SpyNote Malware Targets Banking Applications](https://blog.pradeo.com/fr/spynote-malware-cible-applications-bancaires)
