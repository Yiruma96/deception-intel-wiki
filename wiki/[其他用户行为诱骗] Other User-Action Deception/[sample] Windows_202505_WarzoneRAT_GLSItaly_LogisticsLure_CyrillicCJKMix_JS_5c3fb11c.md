# [sample] Windows 2025-05 WarzoneRAT（AveMariaRAT）意大利 GLS 快递通知 JS 加载样本（UTF-16LE 编码与西里尔/葡中文死代码混淆 · 5c3fb11c）

* **攻击类型**：其他用户行为诱骗（国际快递派送通知 JScript 诱饵投递与多语种死代码反分析混淆 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2025-05-23（MalwareBazaar 归档首次捕获） · 面向意大利及欧洲物流收件人群（文件名仿冒意大利 GLS 快递派送通知，脚本尾部混杂葡萄牙语及乱码汉字死代码注释）；具体受害人数与涉案金额未在原档案披露
* **涉事软件与样本**：原始交付文件名 `GLS Italy - Notifica spedizione V9 3564.js`（`145,888` 字节，1,894 行，UTF-16LE BOM `0xFFFE` 编码开头） · 情报归属家族 `WarzoneRAT` / `AveMariaRAT`（MalwareBazaar 标签：`AveMariaRAT`） · 未见明文 C2 URL（内层 PowerShell 执行环境检查后经 Base64 与 `WebClient` 动态拉取二阶段载荷） · 样本 SHA-256：`5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444`（原始加密归档 ZIP SHA-256：`159fb260bc95a90d6ac756dcbb5af32dd9c70ab47dd27efa0a0d2363bbfe207e`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/WarzoneRAT-GLS-JS_5c3fb11c406f_5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/WarzoneRAT-GLS-JS_5c3fb11c406fdd5f.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：意大利 GLS 物流派送通知文件名诱饵投递

* **行为序列与强迫交互**：
  1. 攻击者将恶意 JScript 脚本命名为意大利语快递派送通知格式 `GLS Italy - Notifica spedizione V9 3564.js`，通常随压缩附件投递给目标收件人。
  2. 在默认隐藏已知文件扩展名或物流急件催收心理驱动下，受害者双击该文件触发 Windows 脚本宿主 `wscript.exe` 运行。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文或对话框话术（诱饵主题直接体现于意大利语文件名 `"GLS Italy - Notifica spedizione V9 3564.js"`，意为“GLS 意大利 - 发货通知 V9 3564”）。

#### 阶段 2：UTF-16LE 编码与跨语种死代码膨胀规避静态扫描

* **行为序列与强迫交互**：
  1. 全文采用 `UTF-16LE`（带 `FF FE` BOM）编码存储，使仅针对单字节 ASCII/UTF-8 扫描的轻量提取器难以识别内嵌指令关键字。
  2. 脚本前后两段充斥近两千行无实际控制流作用的膨胀函数（返回随机西里尔字母乱串）及疑似复用南美混淆模板遗留的葡萄牙语/二次编码损坏汉字伪注释，干扰人工分析与静态签名。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：动态拼装脚本并执行沙箱与分析工具检测

* **行为序列与强迫交互**：
  1. 在脚本中段（第 920–960 行），恶意逻辑按西里尔字符串分隔符拆分片段并动态求值（`eval`），组装 `ActiveXObject` 执行入口并调用隐藏的 PowerShell（传入经过字符替换与 Base64 编码的 UTF-16LE 指令块）。
  2. 解码后的 PowerShell 首先强制启用 TLS 1.2 并枚举本地是否运行 `Wireshark`、`apateDNS` 或 `analyze` 等流量与动态分析进程；一旦命中分析环境即触发强制重启（`Restart-Computer -force`）并退出。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：拉取远端载荷部署 `WarzoneRAT`（基于原档案情报关联）

* **行为序列与强迫交互**：
  1. 若未检测到分析工具，内层 PowerShell 通过 `WebClient` 下载并解码后续载荷，据原档案与 MalwareBazaar 家族归属（`AveMariaRAT` / `WarzoneRAT`），最终植入具备 UAC 绕过、Defender 排除项修改及凭据窃取能力的远控木马。
  2. 静态分析边界说明：内层下载器采用进一步编码拼接组装远端地址，未在当前脚本静态层直接暴露明文 C2 域名，样本亦不包含自定义密码输入框。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **UTF-16LE 编码头、多语种死代码膨胀与反分析结构锚点（提取自本地实样 `5c3fb11c...js`）**：
  * 样本利用双字节编码遮蔽文本特征，并将有效执行体夹杂在海量西里尔函数与葡/中文伪注释之间（以下仅展示脱敏结构锚点）：
```text
Encoding/Size  : UTF-16LE with BOM (ff fe 0d 00 0a 00 ...) | 145,888 bytes | 1,894 lines
Junk Functions : function tvhfflrlddypyrgpwkvjxfslzhlrldkhxhybgyyrskwgfrhxjr(a, b) {
                   return a + b + "сснвOереПщиев..."; }
Core Stub      : L920-L960 -> 字符串 split + eval 拼装 ActiveXObject 执行 ->
                   PowerShell 字符替换 ('是'/[char]66 -> 'B') 解码 UTF-16LE Base64
Anti-Analysis  : 检测进程 'Wireshark', 'apateDNS', 'analyze' -> 命中则 Restart-Computer -force
Tail Comments  : // Linha 56: 钾时实感瓦 para verificar se um nÃƒÂºmero estÃƒÂ¡ em um array
                 // Linha 300: Fim do cÃƒÂ³digo
```
* **混淆对抗架构与防御缓解**：
  * **架构原理（初始访问 / 执行 / 防御规避）**：结合“物流快递本地化文件名诱饵 + UTF-16LE 文本掩蔽 + 跨语种死代码体积膨胀 + 分析进程检测”，对抗静态字符串扫描与沙箱动态跟踪。
  * **防御缓解措施**：静态检测引擎需在脚本预处理阶段支持 UTF-16LE BOM 自动解码；终端策略应禁用 `.js` 关联 `wscript.exe` 直接运行，并对脚本宿主派生 PowerShell 执行编码命令或查询抓包/分析进程的行为实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444`）：[https://bazaar.abuse.ch/sample/5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444/](https://bazaar.abuse.ch/sample/5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444/)
  * 样本与归档校验：解包实样 SHA-256 `5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444`（`145,888` 字节）；原始加密归档 ZIP SHA-256 `159fb260bc95a90d6ac756dcbb5af32dd9c70ab47dd27efa0a0d2363bbfe207e`（`6,336` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/WarzoneRAT-GLS-JS_5c3fb11c406f_5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/WarzoneRAT-GLS-JS_5c3fb11c406fdd5f.js`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5c3fb11c406fdd5f\5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444.js`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444.zip`
