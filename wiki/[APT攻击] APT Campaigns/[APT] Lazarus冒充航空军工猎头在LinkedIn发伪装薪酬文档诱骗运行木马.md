# [APT] Lazarus 冒充欧美航空军工猎头在 LinkedIn 投递伪装薪酬文档诱骗运行多阶段木马案

* **攻击类型**：APT 鱼叉式社交工程钓鱼 / 虚假招聘诱饵投递（Operation In(ter)ception；LinkedIn 虚假猎头账号建联 + 密码保护 RAR 内嵌恶意 LNK + Living off the Land 无文件脚本执行 + 商业邮件欺诈 BEC 变现）
* **活跃时间与地区**：2019 年 9 月至 12 月（ESET Research 于 2020-06-17 公开披露）；**欧洲与中东地区**多家航空航天及军事防务企业（ESET 协同其中两家受影响的欧洲企业完成取证调查）
* **涉事软件与样本**：
  * **虚假身份与分发渠道**：在 LinkedIn 注册虚假 HR 账号，冒充美国两大防务与航空巨头 **Collins Aerospace**（原 Rockwell Collins）及 **General Dynamics**；辅以配套虚假邮箱与 OneDrive 云盘外链
  * **诱饵与初始载荷**：包含恶意 Windows 快捷方式（LNK）的密码保护 RAR 压缩包、远程托管的伪装职位薪酬说明 PDF 文档、远程托管恶意 XSL 脚本
  * **定制工具与开源改造组件**：Stage 1 定制下载器（含一个携带 `Win32/NukeSped.FX` 的变种，关联 Lazarus 工具集）、Stage 2 C++ 编写的模块化后门 DLL（含样本名 `Inception.dll`）、定制 DLL 加载器、用于探测远程服务器连通性的 Beacon DLL、修改版开源工具 `PowerShdll`（定制 .NET DLL，不调用 `powershell.exe` 即可执行 PowerShell 代码）、定制编译版开源 Dropbox 命令行客户端 `dbxcli`
  * **合法系统工具滥用与伪装路径**：滥用 `WMIC.exe`、`certutil.exe`、`rundll32.exe`、`regsvr32.exe`（曾复制至 `C:\NVIDIA` 并重命名为 `NvDaemon.exe`）；伪装 Intel、NVidia、Skype、OneDrive、Mozilla 与 Dell 等知名厂商/软件命名，如 `C:\ProgramData\DellTPad\DellTPadRepair.exe` 与 `C:\Intel\IntelV.cgi`
  * **代码签名证书**：2019 年 10 月攻击活跃期间签发给美国宾夕法尼亚州真实注册公司 **16:20 Software, LLC**（2010 年 5 月成立）的数字证书，用于签名定制下载器、后门及 `dbxcli`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：LinkedIn 冒充知名防务航空企业 HR 主动私信建联

* **行为序列与强迫交互**：
  1. 攻击者事先在 LinkedIn 平台批量创建虚假 HR 代表档案，专门冒充 **Collins Aerospace** 与 **General Dynamics** 等知名欧美航空航天及军工防务巨头的人力资源工作人员。
  2. 攻击者通过 LinkedIn 检索锁定欧洲与中东地区航空、军工企业内的特定技术与业务岗位员工，利用 LinkedIn 站内私信功能主动发送高吸引力虚假职位邀约。
  3. 在取得目标员工关注并建立初步互动后，攻击者将恶意文件顺势引入对话流程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者冒充 Collins Aerospace 与 General Dynamics 等知名防务航空企业 HR 代表，在 LinkedIn 私信中向目标公司员工发送极具吸引力但完全虚构的高薪职位招聘邀约，并在赢得关注后宣称发送与该职位及薪酬相关的文件以诱使对方查收。

#### 阶段 2：投递加密 RAR 归档与伪装薪酬 PDF 触发 LNK 载荷

* **行为序列与强迫交互**：
  1. 攻击者或直接通过 LinkedIn 对话窗口发送恶意文件，或使用与虚假 LinkedIn 身份配套的伪造电子邮箱发送附带 OneDrive 下载链接的邮件，引导受害者下载。
  2. 下载文件为一个受密码保护的 RAR 压缩包，内部藏有恶意 LNK 快捷方式，整体伪装成该虚构职位的职位说明与薪酬方案文档。
  3. 受害者在工作电脑解压并打开该 LNK 文件后，LNK 随即启动命令提示符（`cmd.exe`），在默认浏览器中打开一份托管在远程服务器上的 PDF 文档。
  4. 屏幕上展示的 PDF 看似载有该应聘职位的详细薪酬信息，实则仅作为分散注意力的诱饵；与此同时，`cmd.exe` 在后台新建目录、将系统工具 `WMIC.exe` 复制至该目录并重命名，进而注册计划任务定期调用重命名后的 `WMIC.exe` 解析执行远程恶意 XSL 脚本，由此确立初始立足点与持久化。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 压缩包及打开后展示的远程 PDF 文件被伪装为“所涉招聘职位的相关文档与薪酬信息（salary information for the reputed job positions）”，借此掩护后台命令行与计划任务创建过程。

#### 阶段 3：Living off the Land 载荷链部署、数字签名伪装与内网横向探测

* **行为序列与强迫交互**：
  1. 计划任务定时触发的远程 XSL 脚本下载 Stage 1 定制下载器，并利用 `rundll32.exe` 或定制 DLL 加载器加以执行（操作全程还滥用 `certutil.exe` 对 Base64 编码载荷进行解码，并用 `regsvr32.exe` 与创建系统服务等方式执行或驻留）。
  2. Stage 1 下载器负责拉取 Stage 2（C++ 模块化后门 DLL，含 `Inception.dll`）并在自身内存中直接运行；攻击期间攻击者多次重新编译 Stage 1 载荷以规避特征查杀，并为下载器、后门和 `dbxcli` 签上 **16:20 Software, LLC** 的有效代码签名证书。
  3. Stage 2 后门定期向 C2 发送 HTTPS 心跳请求，回传计算机基本系统信息（通过查询注册表获取 Windows 产品名、CPU 型号与用户名等），并按指令加载额外模块（如部署修改版 `PowerShdll` 在不调用 `powershell.exe` 的情况下执行 PowerShell 代码）。
  4. 攻击者将系统工具复制至 `C:\NVIDIA` 等目录并重命名为 `NvDaemon.exe` 等合法样式，将恶意文件伪装为 `DellTPadRepair.exe`、`IntelV.cgi` 等知名软硬件名称；随后通过查询 AD 域服务器、扫描 IP 子网及暴力破解系统账号在内网横向扩展。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：机密文件打包外传与商业邮件欺诈（BEC）资金盗骗

* **行为序列与强迫交互**：
  1. 攻击者从失陷企业主机搜集敏感技术资料与商务信息（从其 LinkedIn 定向锁定的岗位头衔可印证对技术与商务情报的双重意图），使用 RAR 压缩打包后，借助定制编译的 Dropbox 命令行客户端 `dbxcli` 上传至云端完成数据外传。
  2. 在至少一起被调查的案件中，攻击者并未止步于间谍窃密，而是进一步接管受害者的企业电子邮箱，将其转化为商业邮件欺诈（BEC）变现通道：攻击者利用受害者邮箱中既有的业务往来记录，向该目标企业的一家客户发送邮件，要求对方将一笔待付账款（pending invoice）汇入攻击者指定的银行账户。
  3. 为维持后续沟通欺骗性，攻击者还专门注册了与受害者高度相似的仿冒邮箱地址与该客户周旋并催促付款；最终由于客户对请求金额产生疑问，主动联系受害者真实正确的企业邮箱核实，才使该起 BEC 企图暴露并败露。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 在 BEC 阶段，攻击者利用受害者失陷邮箱中的既有往来沟通记录向其客户发信，要求客户将一笔待付发票款项支付至攻击者控制的银行账户，并在客户询问金额疑点时使用仿冒邮箱持续催促付款。

---

### 真实样本静态逆向与代码对抗特征

* **Living off the Land（离地攻击）核心链条**：
  * `cmd.exe` 创建计划任务调用重命名副本 `WMIC.exe` 解析执行远程恶意 XSL 脚本；
  * `certutil.exe` 解码 Base64 编码的二进制载荷；
  * `rundll32.exe` 与重命名后的 `regsvr32.exe`（如 `C:\NVIDIA\NvDaemon.exe`）加载恶意 DLL；
  * 修改版 `PowerShdll`（定制 .NET DLL）在不启动 `powershell.exe` 进程的前提下执行 PowerShell 脚本；
  * `CreateProcessA` API 启动后续载荷可执行文件，并创建 Windows 服务实现持久化。
* **代码混淆与反分析特征**：Stage 1 下载器在行动期间经历多次重编译；定制恶意代码内部采用了控制流平坦化（control-flow flattening）与动态 API 加载（dynamic API loading）以阻碍静态逆向分析。
* **合法品牌与证书滥用**：
  * 路径伪装示例：`C:\ProgramData\DellTPad\DellTPadRepair.exe`、`C:\Intel\IntelV.cgi`、`C:\NVIDIA\NvDaemon.exe`（同时滥用 Intel、NVidia、Skype、OneDrive 与 Mozilla 名称）。
  * 代码签名：在 2019 年 10 月行动期间使用签发给美国宾夕法尼亚州 `16:20 Software, LLC` 的证书对定制下载器、后门与 `dbxcli` 进行数字签名。
* **归因线索**：虽无单一决定性归因铁证，但目标行业筛选、LinkedIn 虚假猎头话术、开发环境与反分析手法与 Lazarus 高度一致，且其中一个 Stage 1 变种直接携带了 ESET 归因于 Lazarus 工具集的 `Win32/NukeSped.FX` 样本。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET WeLiveSecurity: Operation In(ter)ception: Aerospace and military companies in the crosshairs of cyberspies](https://www.welivesecurity.com/2020/06/17/operation-interception-aerospace-military-companies-cyberspies)
