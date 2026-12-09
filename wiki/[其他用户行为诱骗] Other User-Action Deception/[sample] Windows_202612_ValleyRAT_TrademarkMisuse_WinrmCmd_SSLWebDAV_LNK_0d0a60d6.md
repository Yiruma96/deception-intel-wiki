# [sample] Windows 2026-12 ValleyRAT 商标侵权恐吓 LNK（滥用 winrm.cmd 代理与 SSL WebDAV 加载实样 · 0d0a60d6）

* **攻击类型**：其他用户行为诱骗 · 商标侵权法务恐吓诱饵、系统管理脚本代理执行与加密 WebDAV 远程加载（Initial Access / Execution / Defense Evasion） · 借法务合规通知文件名诱导双击快捷方式，并利用系统内置管理脚本代理执行远程 HTTPS WebDAV 共享上的掩护文本与二阶段批处理载荷
* **活跃时间与地区**：2026-12-05 首次捕获归档（MalwareBazaar 归档标签：`lnk, ValleyRAT`；LNK 内部目标访问时间戳记录为 `2026-10-22`） · 面向电商、品牌运营及企业客服人员的英文法务恐吓投递；原档案未披露具体受害区域、感染数量与涉案金额
* **涉事软件与样本**：
  * **快捷方式载体**：原档案记录原始交付名称为 `trademark misuse remova.lnk`（标准 Windows Shell Link 二进制，实测 `2,005` 字节，魔数 `4c00000001140200`；图标指向 `%SystemRoot%\System32\shell32.dll` 索引 `70` 伪装为常规文档图标，窗口显示属性 `ShowCommand=7` 以最小化非激活方式运行）
  * **系统代理与构造环境元数据（提取自本地实样 LNK 结构）**：执行目标指向系统内置远程管理批处理 `C:\Windows\System32\winrm.cmd`（`%SystemRoot%\system32\winrm.cmd`）；`TrackerDataBlock` 记录构造主机名 `win-20260909ymr`，属性存储包含构建上下文 SID `S-1-5-21-3616664827-837508766-1002032744-500`（Administrator RID `500`）
  * **远程 WebDAV 主机与路径（已去活）**：仿冒微软拼写域名 `lai[.]windowss[.]help`（通过 `@SSL\webdav\` 共享访问掩护文本 `1[.]txt` 与二阶段批处理 `49yyy[.]cmd`）
  * **恶意家族**：`ValleyRAT`（银狐系，MalwareBazaar 归档标签与原档案家族归属；本地归档仅含入口 `.lnk` 文件，下游远程文本与脚本载荷未落盘）
  * **SHA-256**：`0d0a60d6d29129dbfdfd9949ac0fad1cd12ebfc305d9b22fffbcee0706b6702f`（原始压缩归档 SHA-256：`e0d8025ca11b9590298176ab54e88d6fb15633e20fb26340077821319939cd09`，体积 `999` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ValleyRAT-WinRM-WebDAV-LNK_0d0a60d6d291_0d0a60d6d29129dbfdfd9949ac0fad1cd12ebfc305d9b22fffbcee0706b6702f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ValleyRAT-WinRM-WebDAV-LNK_0d0a60d6d29129db.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商标侵权法务恐吓诱饵投递

* **行为序列与强迫交互**：
  1. 依据原档案情报记录，攻击者主要针对电商、品牌运营及企业客服人员投递名为 `trademark misuse remova.lnk` 的快捷方式，借“商标侵权投诉/下架通知”制造法务合规压力并诱导双击查验。
  2. 该快捷方式借助系统图标库第 `70` 号文本文档样式图标掩饰可执行链接属性，本地 `.lnk` 二进制内部不包含额外的界面弹窗文案或假密码框。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案元数据记录）】**
> * `"trademark misuse remova.lnk"`（英语：“商标滥用/侵权移除通知.lnk”）

#### 阶段 2：借系统管理脚本代理并实施字符拆分避检

* **行为序列与强迫交互**：
  1. 受害者双击快捷方式后，并未直接拉起常规命令终端或脚本解释器，而是以最小化无焦点模式启动系统内置的远程管理批处理工具（`winrm.cmd`）。
  2. 参数字段利用命令分隔符与批处理转义符号拆分执行关键字，借助系统内置脚本的命令行上下文绕过针对常见解释器的直接规则匹配。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：加密 WebDAV 共享前台掩护与远端脚本加载

* **行为序列与强迫交互**：
  1. 代理参数借助 Windows WebClient 机制，通过加密 WebDAV（`@SSL`）通道连接至仿冒微软拼写域名 `lai[.]windowss[.]help` 的远程共享目录。
  2. 执行链采用双轨操作：前台打开远程文本 `1[.]txt` 作为法务通知掩护文档稳住受害者，后台同步调用同目录远端批处理 `49yyy[.]cmd` 推进载荷下载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（远端 `1[.]txt` 内容未随本地 `.lnk` 落盘）。

#### 阶段 4：后续远控载荷植入边界

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报归因，远程批处理进一步用于在终端落地并驻留 `ValleyRAT` 远控木马以实施控制与窃密。
  2. 静态核验边界：本地仅留存 `2,005` 字节的入口 `.lnk` 文件，远端 `1[.]txt` 与 `49yyy[.]cmd` 未在本地归档留存，下游行为细节属外部情报归因。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **对抗架构概念**：
  * **系统辅助脚本代理与字符拆分**：将快捷方式执行目标指向 `winrm.cmd` 等冷门系统内置脚本，并在参数内插入转义符与分隔符打断明文命令行关键词特征识别。
  * **加密 WebDAV 远程无落地调起**：利用支持 SSL 的 WebDAV UNC 路径直接从仿冒域名共享读取掩护文本与远端脚本，降低浏览器或传统本地下载落地阶段的可观测性。
* **防御缓解措施**：
  * 在终端策略中限制外部接收的 `.lnk` 文件调用系统内置管理批处理脚本（如 `winrm.cmd`），并对包含转义拆分特征或远程 WebDAV UNC 路径的快捷方式实施前置拦截。
  * 严控并审计由桌面快捷方式触发的出站 WebClient / WebDAV 远程脚本调用行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/0d0a60d6d29129dbfdfd9949ac0fad1cd12ebfc305d9b22fffbcee0706b6702f/](https://bazaar.abuse.ch/sample/0d0a60d6d29129dbfdfd9949ac0fad1cd12ebfc305d9b22fffbcee0706b6702f/)（来源池：`live_malwarebazaar`；首次捕获：`2026-12-05`；原始文件名：`trademark misuse remova.lnk`）
  * **完整 SHA-256**：`0d0a60d6d29129dbfdfd9949ac0fad1cd12ebfc305d9b22fffbcee0706b6702f`（原始压缩归档 SHA-256：`e0d8025ca11b9590298176ab54e88d6fb15633e20fb26340077821319939cd09`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ValleyRAT-WinRM-WebDAV-LNK_0d0a60d6d291_0d0a60d6d29129dbfdfd9949ac0fad1cd12ebfc305d9b22fffbcee0706b6702f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ValleyRAT-WinRM-WebDAV-LNK_0d0a60d6d29129db.lnk`
