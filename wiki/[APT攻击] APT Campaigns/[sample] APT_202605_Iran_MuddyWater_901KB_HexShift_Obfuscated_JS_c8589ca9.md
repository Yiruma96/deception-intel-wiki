# [sample] APT 2026-05 伊朗 MuddyWater 901 KB 高强度多函数偏移混淆加载器 VfZUSQi6oerKau.js 实样

* **攻击类型**：APT 恶意脚本加载器投递 · 重度算术偏移混淆 JScript 加载器（Multi-Stage Loader / Dropper）
* **活跃时间与地区**：2026-05-10 首次捕获 · 关联伊朗国家级威胁组织 MuddyWater（Mango Sandstorm）针对中东及欧美目标企业内网的投递行动（原文未披露具体受害单位数量或地区统计数字）
* **涉事软件与样本**：原始样本 `VfZUSQi6oerKau.js`（`901,738` B，家族归类 `MuddyWater-HeavyObf-JS`，情报标签 `apt, ChainShell, js, muddywater, TsundereBot`）；利用 Windows Script Host（`wscript.exe`）执行；常见二阶段部署目标涉及合法远程监控管理工具（如 Atera、SimpleHelp、Syncro RMM）或定制后门（静态层面 C2 地址未解出）；SHA-256 为 `c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d`；本地样本总库路径为 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MuddyWater-HeavyObf-JS_c8589ca99952_c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MuddyWater-HeavyObf-JS_c8589ca999526f24.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借失陷机构邮箱投递含脚本的压缩归档

* **行为序列与强迫交互**：
  1. 攻击者借助被劫持的机构邮箱向外发送鱼叉钓鱼邮件，附件内包含携带混淆 JScript 加载器 `VfZUSQi6oerKau.js`（`901,738` 字节）的压缩包。
  2. 通过受信任或既有业务往来机构邮箱身份背书，诱导目标企业人员下载并解压归档文件（原档案未披露具体邮件主题、发件人与社工正文）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导双击触发 `wscript.exe` 解析近 1 MB 混淆脚本

* **行为序列与强迫交互**：
  1. 受害者解压后双击执行 `VfZUSQi6oerKau.js`，触发 Windows 系统自带脚本宿主 `wscript.exe` 加载该带 UTF-8 BOM 头（`0xefbbbf`）的重度混淆 JS 文件。
  2. 脚本在运行期首先进入自校验旋转环与四重包装偏移函数解码流程，逐步从 `\x` 十六进制转义字符串池中动态还原后续指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：二阶段载荷还原与 RMM / 后门驻留（基于组织常规战术）

* **行为序列与强迫交互**：
  1. 按照原档案记录的 MuddyWater 投递模式，此类高体积混淆 JS 加载器在运行期完成字符串解码后，用于拉取并部署合法 RMM 工具（如 Atera、SimpleHelp、Syncro）或定制后门，以在中东/欧美目标企业内网建立长期远程控制通道。
  2. 静态实证边界：由于本样本近 1 MB 字符串表采用高度混淆与 `\x` 十六进制转义，静态分析阶段未直接解出明文下载 URL 或 C2 地址，亦不含可见社工文本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **载体格式与字节特征**：纯文本 JScript 文件（`.js`），实测体积 `901,738` 字节（约 901 KB），文件头魔数为 `0xefbbbf28`（UTF-8 BOM `0xefbbbf` 紧接左括号 `(`），`printable_ratio` 达 `0.999`，从文件头至文件尾均呈现高密度混淆结构。
* **四层包装偏移混淆与旋转解码机制**：
  * 样本构建了四重包装偏移索引函数（`v` / `z` / `f` / `B`），并通过带常量差值的索引表达式调用底层查表函数，例如：
    * `j(L-0x3aa,X)`
    * `j(X-0x384,L)`
  * 配合自校验数组旋转循环（`while(!![])` 结构）与 `\x` 十六进制转义字符串表，使静态字符串提取与文本层直接解析难以还原真实调用目标与 C2 指标。
* **家族载荷谱系关联**：该 901 KB `.js` 加载器与同组织其他已归档载体（如微软可信签名 MSI 与 2.17 MB PowerShell `reset.ps1`）共同构成伊朗 APT 覆盖 MSI / PS1 / JS 的多格式投递谱系。
* **关联父事件档案**：`wiki/[APT攻击] APT Campaigns/[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门.md`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原文未附外部网页报告链接（本档案为单包样本静态实证记录，关联父事件见同目录 `[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：[MalwareBazaar（SHA-256：c8589ca9）](https://bazaar.abuse.ch/sample/c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d/)
  * 完整 SHA-256：`c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MuddyWater-HeavyObf-JS_c8589ca99952_c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MuddyWater-HeavyObf-JS_c8589ca999526f24.js`
