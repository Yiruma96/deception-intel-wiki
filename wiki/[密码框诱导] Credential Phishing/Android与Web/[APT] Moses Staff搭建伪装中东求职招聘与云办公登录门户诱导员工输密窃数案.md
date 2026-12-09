# [APT] Moses Staff搭建伪装中东求职招聘与云办公登录门户诱导员工输密窃数案

* **攻击类型**：密码框诱导（求职招聘与企业云办公克隆门户钓鱼）与政治破坏性加密勒索
* **活跃时间与地区**：2021年9月—2025年持续活跃 · 以色列及中东地区（涵盖国防军人员、军工承包商 Rafael、IT 与云服务商 UST Global Israel、电力公司、市政机关及律所）
* **涉事软件与样本**：伪装及运维域名包括求职/服务类钓鱼域（`dreamy-jobs[.]com`、`wazayif-halima[.]org`、`israel-talent[.]com`、`israel-talent[.]xyz`、`tecret[.]com`、`cavinet[.]org`、`kanplus[.]org`、`termite[.]nu`）及公开泄密站（`moses-staff[.]io`、`moses-staff[.]se`、`moses-staff[.]to`）；后台基础设施依托一次性 ProtonMail 账号、EDIS Global/Impreza Host 廉价 VPS 及 Cryptomus 加密微支付（归集钱包 `1K93styPFkDGsTYNjgqaDN6xWy5NmUDLhh` 累计 90 笔交易、约 0.1537 BTC）；后渗透载荷含 `IISpool.aspx` Webshell、`OICe.exe` 命令代理、`PyDCrypt`（`csrss.exe`）、`DCSrv`（`svchost.exe`）与已签名 `DCDrv.sys` 驱动

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：基础设施匿名采购与招聘/云服务仿冒域名部署

* **行为序列与强迫交互**：
  1. DomainTools 披露的 APT35（Charming Kitten）泄密账本证实，Moses Staff 与其共用同一套后勤采购体系：为单次任务注册即用即弃的 ProtonMail 邮箱，伪造欧洲、以色列或俄罗斯人员身份，通过 Cryptomus 以每笔约 €12–€18 的微额加密货币向欧洲服务商租用低价 VPS。
  2. 攻击者成簇注册中东本土人才招聘、职业中介与模糊技术服务主题域名（如 `israel-talent[.]com`、`wazayif-halima[.]org`、`dreamy-jobs[.]com`），并跨 `.com`、`.org`、`.xyz` 等多顶级域注册以扩大误输入捕获面。
  3. 域名与 VPS 通常静默数周后于行动前激活，在服务器上部署仿冒 Microsoft、企业 Webmail、VPN 与云管理后台的凭据采集门户。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 借鉴 Charming Kitten 惯用的职业招聘、人才服务及技术外包品牌包装，在仿冒中东本土招聘机构与企业办公服务的网站上呈现克隆的 Microsoft、Webmail、VPN 及云后台登录界面，面向工程师、分析师及政企员工实施凭据诱导。

#### 阶段 2：求职/业务通知引流与克隆登录框窃密

* **行为序列与强迫交互**：
  1. 攻击者借助职业招聘机会、业务文档或账号验证通知诱骗以色列政企与科技国防从业人员访问克隆门户。
  2. 受害者在未甄别伪装域名的情况下，于克隆 SSO 或 Webmail 密码框中输入企业域账号、邮箱及 VPN 凭据，攻击者随即回收有效账号用于内网探测与云邮箱访问。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：公网漏洞并发突破与内网凭证横向扩面

* **行为序列与强迫交互**：
  1. 除利用钓鱼获取的有效凭据登录 VPN 与云面板外，Check Point 调查指出该组织亦利用目标公网暴露的 Microsoft Exchange 等已知漏洞，向 IIS 目录植入带口令校验的混淆 Webshell（`IISpool.aspx`）及辅助工具 `OICe.exe`、`PsExec`。
  2. 攻击者在目标内网采集域名、主机列表与管理员凭据汇总为 `victim_info` 清单，据此为每家受害机构单独编译硬编码环境参数的 `PyDCrypt` 载荷，并借助窃取的管理员凭据通过 PowerShell、PsExec 与 WMIC 在内网横向分发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面话术。

#### 阶段 4：不索赎金的全盘加密锁死与政治泄密

* **行为序列与强迫交互**：
  1. `PyDCrypt` 解密释放伪装为 `svchost.exe` 的主加密载荷 `DCSrv`，安装合法签名的开源 DiskCryptor 驱动 `DCDrv.sys` 并重启生效。
  2. 到达预定引爆时间后，`DCSrv` 多线程加密所有逻辑盘并覆写引导扇区（Bootloader），使主机重启后直接锁死在引导口令界面，全盘显示政治宣言与泄密网站入口而不提供任何付费解密选项。
  3. 窃取的国防承包商简历、内部通讯、市政及律所档案经由 `moses-staff[.]se` / `.io` / `.to` 及 TOR 镜像公开释放以制造舆论与心理震慑。
* **真实诱骗原话 / 界面文案**：

> **【引导锁屏与泄密宣言原文】**
> * 引导界面锁屏提示：`"Hacked By <https://moses-staff.se> ! Join Us in Telegram : <https://t.me/moses_staff>"`（"已被 moses-staff.se 黑入！加入我们的 Telegram..."）
> * 公开宣言口号：`"Fight against the resistance and expose the crimes of the Zionists in the occupied territories."`（"反抗并揭露占领区犹太复国主义者的罪行。"）
> * 心理威慑标语：`"we see you, we can touch you, and your secrets are ours."`（"我们看得见你们，触碰得到你们，你们的秘密归我们所有。"）

---

### 真实样本静态逆向与代码对抗特征

* **Webshell 混淆与口令校验机制**：Check Point 对 `IISpool.aspx`（V1/V2，如 MD5 `680ce7d56fc427ee2fbedb5baea59d68`、`1094aa25e2d637e7f5795edd6c0f60e4`）分析显示，其基于开源 ASPX Webshell 改造并采用随机长标识符混淆；进入控制面板前会将输入口令经 MD5 摘要后与硬编码哈希值 `52a04efc6a0e7facf34dcc36a6d1ce6f` 比对，校验通过后签发 2 小时有效 Cookie。

![静态分析实景（报告原图）：Check Point 披露的混淆 ASPX Webshell 口令 MD5 校验代码片段](../../assets/report_screenshots/p2_cred/research-checkpoint-com-2a00a8c238_eb058b97.png)

* **多阶段载荷封装与对称密钥缺陷**：`PyDCrypt`（`C:\Users\Public\csrss.exe`，MD5 `e776c4e24c00fa3eeba68cde38ae24f3`）使用带 `--key` 加密的 PyInstaller 打包，内嵌多轮 Base64 与 XOR 加密的 `DCSrv`（`C:\Users\Public\svchost.exe`，MD5 `7be30062c1a2c42a7061dfbfec364588`）及 `PsExec` 副本。由于攻击者未采用非对称混合加密，而是基于主机名加固定盐值经多轮 MD5 迭代截取生成 31 位对称密钥，并在命令行传递或日志留存参数，客观上为通过 EDR 命令行日志或逆向密钥派生逻辑恢复引导密码提供了可行性。
* **签名驱动滥用与引导劫持**：`DCSrv` 从资源段释放已合法签名的 32/64 位 `DCDrv.sys` 写入驱动目录以绕过系统驱动签名强制校验（DSE），注册 `DCUMSrv` 与 `DCDrv` 服务实现持久化，并通过标准 DiskCryptor IOCTL 接口触发卷加密与引导加载器（资源段 DLL 导出 `IsEFI`、`InstallLoader`）覆写。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Uncovering MosesStaff techniques: Ideology over Money - Check Point Research](https://research.checkpoint.com/2021/mosesstaff-targeting-israeli-companies)
  * [Moses Staff Infrastructure and Phishing Portals - DomainTools Investigations](https://dti.domaintools.com/research/the-apt35-dump-episode-4-leaking-the-backstage-pass-to-an-iranian-intelligence-operation)
