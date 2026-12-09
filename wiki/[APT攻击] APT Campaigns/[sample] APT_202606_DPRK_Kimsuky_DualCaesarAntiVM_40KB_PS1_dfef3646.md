# [sample] APT 2026-06 朝鲜 Kimsuky 组织 40 KB 双偏移凯撒反虚拟机后门 ynteok4g.idw.ps1（+19/+22 凯撒混淆 + vmtools 探测实样）

* **攻击类型**：APT 鱼叉渗透后续载荷（Post-Exploitation / Recon & Infostealer Backdoor）· 双偏移凯撒加密 PowerShell 侦察与窃密脚本
* **活跃时间与地区**：2026-06-18 首次捕获（与 94 KB 多态文档诱饵 `Shadows of BlackwoodHotel.pdf.lnk` 同日捕获） · 关联朝鲜 Kimsuky 针对政策学者及政企终端的定向窃密行动（原文未披露具体受害机构数量或地域统计）
* **涉事软件与样本**：原始样本 `ynteok4g.idw.ps1`（`40,134` B，家族归类 `Kimsuky-DualCaesar-PS1`，情报标签 `Kimsuky, ps1`）；借助 PowerShell `-WebSession` 发起 HTTP 回连，拼接 URL 碎片为 `'hxxp://','uni[.]sit','e[.]j','e'`（已去活）并指向远端 `logs/` 上传路径；SHA-256 为 `dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00`；本地样本总库路径为 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-DualCaesar-PS1_dfef36469751_dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-DualCaesar-PS1_dfef36469751fbd8.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置鱼叉附件诱导与 PowerShell 后门落地

* **行为序列与强迫交互**：
  1. 攻击者通过政策研究、约稿或涉政/外交主题的 CHM、LNK 或 HWP 鱼叉钓鱼附件完成初始投递，诱使目标学者或政企人员打开附件并触发前置执行链。
  2. 前置下载/释放逻辑将 `40,134` 字节的 PowerShell 侦察与信息窃取脚本 `ynteok4g.idw.ps1` 落地并投入运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：双偏移凯撒解码与反虚拟机环境探测

* **行为序列与强迫交互**：
  1. 脚本启动后，先调用文本头部定义的两套内联凯撒移位解码函数（同一载荷数组内混用 `+19` 与 `+22` 两种字符移位偏移量），动态解密出敏感探测关键词。
  2. 同时通过字符串碎片拼接构造 VMware 与 VirtualBox 沙箱特征词（`vmtoolsd`、`vboxservice`、`vmwaretray`、`'v','m','s','rv','c'` 与 `'vmt'+'ool'+'s'`），校验当前宿主是否处于安全分析虚拟机环境中，若命中沙箱特征则规避后续敏感行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：宿主机信息采集与 HTTP 回连外传

* **行为序列与强迫交互**：
  1. 通过环境核验后，脚本还原经过移位处理的浏览器 User-Agent 字符串，并利用分段拼接的回连地址（静态可见 `'hxxp://','uni[.]sit','e[.]j','e'` 碎片）结合 `-WebSession` 参数发起 HTTP 会话交互。
  2. 按原档案记录，后门在真实目标终端持续采集文档、按键与浏览器凭据等敏感数据，并通过远端 `logs/` 目录路径完成数据外传（注：静态字节层已确证双偏移解码、反虚拟机探测串、UA 移位串、`-WebSession` 及分片 URL 结构，完整域名拼接后的远端响应行为属于动态交互阶段）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **载体格式与文本指纹**：100% 可打印文本 PowerShell 脚本（`.ps1`），实测体积 `40,134` 字节，文件头魔数 `0x66756e63`（ASCII `func`，对应 `function` 定义起首）。
* **双偏移凯撒加密对抗机制**：
  * 脚本在同一数组内混用 `+19` 与 `+22` 两种字符移位运算对抗静态关键词扫描，核心解码表达式结构如下：
    ```powershell
    ToCharArray()|%{$c=[int]$_;...($c-97+19)%26}
    ```
  * 与之并行的 `+22` 移位例证包括：
    * `cteula` 经 `+19` 移位解码还原为 `vmware`；
    * `zqywvzg` 经 `+22` 移位解码还原为 `vmupsvc` 风格探测词。
* **反虚拟机特征拆词拼接**：除凯撒密文外，样本还混用单字符数组及加号拆词拼接虚拟机进程/服务探测指标，包括 `vmtoolsd`、`vboxservice`、`vmwaretray`、`'v','m','s','rv','c'` 及 `'vmt'+'ool'+'s'`。
* **隐蔽通信与 C2 拆词特征**：脚本尾部包含经移位混淆的浏览器 User-Agent 字符串、`-WebSession` 会话调用、`logs/` 外传目录标识，以及拆分为多段的字符串连接 URL 碎片 `'hxxp://','uni[.]sit','e[.]j','e'`。
* **关联父事件档案**：`wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原文未附外部网页报告链接（本档案为单包样本静态实证记录，关联父事件见同目录 `[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：[MalwareBazaar（SHA-256：dfef3646）](https://bazaar.abuse.ch/sample/dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00/)
  * 完整 SHA-256：`dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-DualCaesar-PS1_dfef36469751_dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-DualCaesar-PS1_dfef36469751fbd8.ps1`
