# [sample] Windows 2026-12 WARDENStealer 10.7 KB 极简微型 MSI（伪装 Microsoft Systems Inc EdgeUpdSvc 与内联脚本上报实样 · dc138598）

* **攻击类型**：其他用户行为诱骗（假浏览器更新页社工投递、无签名微型 MSI 品牌冒充与内联脚本静默投递 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档，来源池 `live_malwarebazaar`） · 面向 Windows 桌面终端用户；具体受害地域、感染规模与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **载体容器与品牌冒充**：未签名 Windows Installer 安装包（`10,752` 字节，OLE2 复合文档，无 `\x05DigitalSignature` 数字签名流）；属性表伪造 `Manufacturer`=`Microsoft Systems Inc`、`ProductName`=`EdgeUpdSvc`、`ProductVersion`=`1.0.1`，创建工具标识 `Windows Tool Suite`，内嵌精简安装控制项 `LIMITUI` 与占位文件 `note.txt`（`#cab1.cab`）
  * **推广归因与外联端点（已去活）**：内置自定义属性 `CID`（默认 `tgrot4b4i`）、`SUBID`（默认 `vg807e1652`）及 `PBD`（默认 `LiFEofareBeL[.]cOM`）；回传与载荷拉取路径 `hxxps://lifeofarebel[.]com/postback?cid=...&subid=...`、`hxxps://lifeofarebel[.]com/report`（标记 `"group":"NASH"`）及 `hxxps://lifeofarebel[.]com/d/c13yvyw`
  * **恶意家族归属**：`WARDENStealer-MicroMSI`（`WARDENStealer` 归属依据原档案与 MalwareBazaar 标签 `msi, WARDENStealer`；本地 `.msi` 实样为内联 VBScript 投递器，二阶段窃密载荷需远端拉取）
  * **高危行为边界**：混合大小写 VBScript 自定义动作、尝试通过 WMI 添加安全软件路径与进程排除、临时目录释放并伪装合法更新进程名（`jucheck.exe` → `GoogleUpdate.exe`）隐藏启动
  * **SHA-256**：`dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954`（加密归档 ZIP SHA-256：`6d12c3af9c2fad449bc4e04f2f5869db24f55a46e10d62b74bf2a852c6243e87`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/WARDENStealer-MicroMSI_dc138598ffae_dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/WARDENStealer-MicroMSI_dc138598ffaeb3cb.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借恶意广告与假更新页投递伪装微软 Edge 服务的微型 MSI

* **行为序列与强迫交互**：
  1. 攻击者结合流量买量与恶意广告或假浏览器更新页面，向目标终端投递仅 `10,752` 字节（约 `10.7 KB`）的极简 `.msi` 安装包，并在安装参数中预设推广联盟归因字段（`CID`、`SUBID`、`PBD`）。
  2. 样本虽无任何微软或第三方数字签名，却在 MSI 摘要信息与属性表中直接填报 `Microsoft Systems Inc` 与 `EdgeUpdSvc`，借“微软 Edge 更新服务”外观与 `LIMITUI` 精简交互配置降低用户警惕并诱导双击安装。
* **真实诱骗原话 / 界面文案**：

> **【MSI 数据库伪装身份字段（静态提取自本地实样）】**
> * 产品名称与版本：`"EdgeUpdSvc"` / `"1.0.1"`
> * 伪造厂商标识：`"Microsoft Systems Inc"`
> * 摘要描述与工具标识：`"Installation Database"` / `"Windows Tool Suite"`
>
> **【原文转述话术】**
> * 原档案记录样本经由恶意广告或假浏览器更新页面诱导用户下载运行该微型 `.msi` 安装程序；安装包本身不含网页登录框、权限弹窗或额外社工对话文本。

#### 阶段 2：安装序列触发内联混淆 VBScript 与联盟归因回传

* **行为序列与强迫交互**：
  1. 用户双击触发 `msiexec.exe` 后，安装序列绕过常规文件部署逻辑（仅含空占位 `note.txt`），直接调用内嵌于 `CustomAction` 的混合大小写混淆 VBScript。
  2. 脚本优先读取安装属性中的渠道参数并补全默认值（`tgrot4b4i` / `vg807e1652`），通过系统内置 HTTP 组件向归因接口 `/postback` 发起 GET 计费回传，并向 `/report` 接口 POST 上报分组标识 `"NASH"`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（`LIMITUI` 模式下内联脚本于后台静默执行）。

#### 阶段 3：拉取二阶段可执行体并伪装合法更新器名称落地运行

* **行为序列与强迫交互**：
  1. 归因上报后，脚本轮询请求 `hxxps://lifeofarebel[.]com/d/c13yvyw`（最多重试 3 次），校验 HTTP `200` 状态、响应长度匹配 `Content-Length` 且大于 `60,000` 字节，并检查文件头是否符合 PE 可执行魔数（`MZ`）；若下载或格式校验失败，则向 `/report` 回传 `dl_fail` 或 `pe_fail` 状态码。
  2. 载荷验证通过后，脚本在 `%TEMP%` 下创建临时目录（`REpAir...`），尝试借助 WMI 对本地安全防护添加目录与进程排除规则，随后将二进制响应先落盘为 `jucheck.exe`，再复制重命名为 `GoogleUpdate.exe` 并删除原临时文件，以静默无窗口方式拉起执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（落盘阶段使用 `jucheck.exe` 与 `GoogleUpdate.exe` 等常见软件更新器文件名进行后台进程伪装）。

#### 阶段 4：情报归属的 `WARDENStealer` 窃密收割与静态边界

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 家族归属（`WARDENStealer`），远端拉取并启动的二阶段可执行体用于窃取终端浏览器凭据及加密钱包敏感数据。
  2. 静态分析边界说明：本地 `10,752` 字节 `.msi` 实样已在字节层证实属性表品牌冒充、内联混淆 VBScript、联盟回传及 WMI 排除配置意图；远端二阶段 PE 位于外部 URL（未内置于本地归档），原档案关联的第三方跨家族事件页面在本地字节中无直接关联证据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简 MSI 载体结构与内联脚本静态锚点（提取自本地实样 `dc138598...msi`，非可执行载荷）**：
```text
Container / Size   : OLE2 Compound File (d0cf11e0a1b11ae1) | 10,752 bytes | Unsigned (no DigitalSignature stream)
Summary / Property : Manufacturer="Microsoft Systems Inc" | ProductName="EdgeUpdSvc" | Version="1.0.1" | LIMITUI
                     ProductCode={F2E1A623-0FA7-496C-8E08-5EAA65F70C1B} | SecureCustomProperties="SUBID;CID;PBD"
Dummy Payload      : #cab1.cab -> note.txt (placeholder)
Inline VBS Flow    : 1) Mixed-case VBScript CustomAction reading CID/SUBID/PBD defaults (tgrot4b4i / vg807e1652)
                     2) Affiliate GET ping -> hxxps://lifeofarebel[.]com/postback?cid=...&subid=...
                     3) JSON POST status ("group":"NASH") -> hxxps://lifeofarebel[.]com/report
                     4) Stage-2 PE fetch -> hxxps://lifeofarebel[.]com/d/c13yvyw (size > 60KB & MZ check)
                     5) Temp dir (%TEMP%\REpAir...) + WMI Defender exclusion attempt + jucheck.exe -> GoogleUpdate.exe
```
* **对抗原理与防御缓解**：
  * **对抗原理**：抛弃传统数 MB 级打包体，以 `10.7 KB` 微型 MSI 承载极简占位文件与混合大小写内联 VBScript，规避基于静态体积、高熵二进制或常规文件释放路径的启发式检测；同时叠加“伪微软服务属性 + 联盟归因按量投递 + WMI 防护豁免 + 合法更新进程名伪装”形成低成本高隐蔽的投递链。
  * **防御缓解**：严格拦截无有效数字签名却声明知名厂商标识（如 `Microsoft Systems Inc`）的外部 `.msi` 安装包；针对 `msiexec.exe` 调度内联脚本 `CustomAction` 发起外网 HTTP 请求、写入 `%TEMP%` 伪装更新文件名及调用 WMI 修改防护排除列表的行为实施实时阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案及本地落盘实样静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954/](https://bazaar.abuse.ch/sample/dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954/)（来源池：`live_malwarebazaar`；情报标签：`msi, WARDENStealer`；首次捕获 `2026-12-03`）
  * **SHA-256**：`dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954`（加密归档包 ZIP SHA-256：`6d12c3af9c2fad449bc4e04f2f5869db24f55a46e10d62b74bf2a852c6243e87`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/WARDENStealer-MicroMSI_dc138598ffae_dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/WARDENStealer-MicroMSI_dc138598ffaeb3cb.msi`
  * **关联本地历史归档路径**：[dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/dc138598ffaeb3cb/dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.msi)；[dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.zip)
