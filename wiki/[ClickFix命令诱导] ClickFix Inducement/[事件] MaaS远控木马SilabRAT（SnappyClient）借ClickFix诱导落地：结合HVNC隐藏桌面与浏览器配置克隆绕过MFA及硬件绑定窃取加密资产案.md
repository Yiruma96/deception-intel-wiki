# [事件] MaaS远控木马SilabRAT（SnappyClient）借ClickFix诱导落地：结合HVNC隐藏桌面与浏览器配置克隆绕过MFA及硬件绑定窃取加密资产案

* **攻击类型**：恶意软件即服务（MaaS）远控木马与加密资产窃密（ClickFix 社会工程学投递结合 HVNC 隐藏桌面交互、浏览器配置克隆及凭证爆破绕过 MFA 与设备绑定）
* **活跃时间与地区**：2025 年底首次现身暗网论坛；2026 年 6 月由 Group-IB 披露技术分析，Broadcom Symantec 于 2026 年 6 月 15 日发布威胁防护通报 · 全球 · MaaS 月租定价 5,000 美元（捆绑代码混淆器另享折扣）；某运营者自称在为期一个月的攻击行动中超过 90% 的受感染主机保持在线状态
* **涉事软件与样本**：
  * **恶意家族与别名**：`SilabRAT`（商业品牌名 `SnappyClient`，常被杀软误识别为打包加载器 `HijackLoader`）；
  * **开发者与生态工具**：俄语威胁行为者 `o1oo1`（同时售卖代码混淆工具 `AsmCrypt`）；
  * **涉事组件与靶向目标**：捆绑动态库 `Target.dll`、远控组件 `TightVNC`、UAC 提权绕过模块（同类手法曾见于 `LockBit` 与 `BlackMatter`）、计划注入目标 Electron 钱包 `Ledger Live` 与 `Trezor Suite`；
  * **域名、C2 与哈希**：两个权威信源均未披露具体钓鱼域名、C2 地址及文件 SHA-256/MD5 哈希（无本地样本归档）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：垃圾邮件与 ClickFix 诱饵投递

* **行为序列与强迫交互**：
  1. 购买 `SilabRAT`（`SnappyClient`）订阅服务的下线运营者自行组织分发行动，主要通过垃圾邮件（email spam）与 ClickFix 社会工程学诱饵开展接触。
  2. 攻击者诱导目标在终端执行受诱骗指令或载荷，完成经 `AsmCrypt` 与 `HijackLoader` 风格打包器混淆伪装后的木马落地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：混淆加载、UAC 绕过与持久化驻留

* **行为序列与强迫交互**：
  1. 载荷落地后借助混淆打包规避静态检测，利用与 `LockBit`、`BlackMatter` 同类的用户账户控制（UAC）绕过机制提升执行权限。
  2. 木马通过注册表键值或计划任务建立持久化驻留，并部署基于 `TightVNC` 的常规远控通道以及按键记录、剪贴板捕获能力以维持长期在线控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：HVNC 隐藏桌面与浏览器配置克隆劫持

* **行为序列与强迫交互**：
  1. 木马在后台拉起隐藏虚拟网络计算（HVNC）桌面会话，在无可见窗口与无鼠标光标移动的情况下静默操控主机，且所有操作均直接源自受害者本机与真实 IP，使服务端风控将其判定为正常会话。
  2. 针对绑定设备指纹或 IP 的现代 Web 防护体系，木马不再仅窃取 Cookie，而是完整克隆浏览器配置文件（含扩展程序、本地存储与指纹特征），并配合 `Target.dll` 挂钩底层文件调用，驱使浏览器加载克隆配置以在用户无感知状态下直接复用已通过 MFA 与密码学设备绑定的活跃登录会话。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Chrome 凭据提取与内置钱包密码爆破

* **行为序列与强迫交互**：
  1. 木马后台模块采用 COM 提权技术绕过 Chrome 的应用绑定加密（App-Bound Encryption）提取浏览器已保存的账号密码与敏感数据。
  2. 持续扫描新感染主机上的本地加密钱包文件，将窃取的浏览器凭证自动输入控制面板内置密码破解器批量尝试解锁钱包密钥库；同时激活剪贴板劫持（clipper）在受害者转账复制地址时暗中替换为攻击者地址，并规划对 `Ledger Live`、`Trezor Suite` 等 Electron 钱包实施代码注入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征
* **混淆打包与挂钩对抗**：样本常结合 `AsmCrypt` 混淆及 `HijackLoader` 打包特征以干扰终端静态查杀；核心辅助模块 `Target.dll` 通过拦截底层文件访问接口，使浏览器透明重定向至攻击者克隆的 Profile 目录，实现前台桌面无干扰下的后台并发会话接管。
* **凭据解密与权限绕过机制**：利用 COM 提权接口突破 Chrome App-Bound Encryption 保护读取凭证，并集成 UAC 绕过与注册表/计划任务持久化。
* **终端防御检测分类（Broadcom Symantec）**：防护方案主要通过文件静态特征、机器学习启发式模型及自适应行为拦截策略（如监控异常权限修改与非受信进程启动行为）识别该木马的加载与远控执行阶段。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New SilabRAT (SnappyClient) MaaS Trojan Uses HVNC & Browser Profile Cloning to Hijack Sessions & Steal Crypto - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/silabrat-trojan-session-hijacking)
  * [SilabRAT (SnappyClient) Protection Bulletin: ClickFix Delivery, HVNC, MFA Bypass & Integrated Wallet Password Cracker - Broadcom Symantec](https://www.broadcom.com/support/security-center/protection-bulletin/silabrat-malware)
