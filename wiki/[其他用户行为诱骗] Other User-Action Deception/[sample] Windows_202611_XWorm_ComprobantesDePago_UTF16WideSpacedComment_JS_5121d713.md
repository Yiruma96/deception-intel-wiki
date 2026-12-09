# [sample] Windows_202611_XWorm_ComprobantesDePago_UTF16WideSpacedComment_JS_5121d713（2026-11-27 西班牙语付款凭证伪装 UTF-16LE 散词注释膨胀 JS 实样）

* **攻击类型**：其他用户行为诱骗 · 商贸付款凭证伪装投递与 UTF-16LE 宽字符散词注释规避（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-27 首次捕获（MalwareBazaar 归档） · 诱饵命名面向西班牙语区财务往来场景；具体受害人数与涉案金额未披露
* **涉事软件与样本**：原始交付元数据名 `COMPROBANTES DE PAGO.js`（UTF-16LE 编码 JScript，实测 `227,674` 字节 / `1,654` 行） · 恶意家族标注 `XWorm` / `XWorm-UTF16Spaced-JS` · 网络 IOC：样本明文内未检出硬编码外部 URL · 样本 SHA-256：`5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623`（归档 ZIP SHA-256：`50da00232853f49b97da364db16321dde5d3fe55e82b45291b136063da835435`，`17,869` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XWorm-UTF16Spaced-JS_5121d713ffad_5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XWorm-UTF16Spaced-JS_5121d713ffad08cf.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：西班牙语财务付款凭证诱导投递

* **行为序列与强迫交互**：
  1. 依据原档案元数据记录，攻击者将脚本文件命名为 `COMPROBANTES DE PAGO.js`，冒充财务转账与付款回执文件向西班牙语区收件人投递。
  2. 样本本体不包含可视化网页界面、权限授予对话框或假密码输入框，完全依托业务文件名诱导用户双击。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案元数据记录）】**
> * `"COMPROBANTES DE PAGO.js"`（西班牙语：“付款凭证.js”）

#### 阶段 2：WSH 宿主解析与宽字符编码隐蔽

* **行为序列与强迫交互**：
  1. 用户双击运行后，系统调用 Windows Script Host（`wscript.exe`）解析该 JScript 文件。
  2. 脚本采用带字节序标记的 UTF-16LE 宽字符编码保存，天然规避仅按单字节 ASCII 或 UTF-8 读取文本的传统静态网关与字符匹配规则。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：词典散词注释与良性结构混淆掩护

* **行为序列与强迫交互**：
  1. 文件内嵌百余行由冷门英文词典词条拼接而成的注释块及大量冗余变量赋值，将有效载荷体量膨胀至约 227 KB，稀释静态特征密度。
  2. 脚本主干混杂类似 WMI 管理查询的脚手架代码（如调用 `SWbemLocator` 查询 `root\cimv2` 并附带葡语错误提示文本），增强源码层面的伪装迷惑性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远控投放归属与静态边界

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报归属，该脚本最终用于部署 `XWorm` 远控木马。
  2. 静态核验边界：本地明文仅呈现 UTF-16LE 编码、大量随机散词变量与 WMI 结构脚手架，未见明文网络地址或二阶段实体，远控落地能力待动态沙箱复核。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **对抗架构概念**：
  * **宽字符与体积膨胀容器**：利用 UTF-16LE 编码打破单字节字符串匹配前提，配合大规模生僻英文散词注释和冗余赋值制造语义噪声，降低词法分析命中率。
  * **系统管理脚本伪装**：在控制流中混入 WMI 对象查询与本地化错误提示文本，模拟常规运维诊断脚本形态。
* **防御缓解措施**：
  * 解除 `.js` 文件默认由 `wscript.exe` 双击执行的关联，网关及静态分析引擎应在字符集归一化并剥离冗余注释后，再对脚本的 `ActiveXObject` 与宿主调用链实施检测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623/](https://bazaar.abuse.ch/sample/5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623/)
  * **完整 SHA-256**：`5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623`（`227,674` 字节；原始归档 ZIP SHA-256：`50da00232853f49b97da364db16321dde5d3fe55e82b45291b136063da835435`，`17,869` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XWorm-UTF16Spaced-JS_5121d713ffad_5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XWorm-UTF16Spaced-JS_5121d713ffad08cf.js`
