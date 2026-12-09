# [sample] Windows 2026-11 MassLogger 采购单诱饵双线框线填充 JS 样本（PO-2062060 · asmdb 体积膨胀 · b0a3a6f2）

* **攻击类型**：其他用户行为诱骗（商贸采购订单文件名诱饵与超长注释/指令表膨胀 JScript 加载 · 初始访问 / 执行 / 防御规避）
* **活跃时间与地区**：2026-11-26 首次捕获（MalwareBazaar 归档） · 面向商贸采购及企业 Windows 办公终端；原始档案未披露具体受害地区、感染规模或涉案金额
* **涉事软件与样本**：原始投递名 `PO-2062060 - HOWYOU.JS`（冒充采购订单文档；`4,477,311` 字节约 `4.48 MB`，7 行明文 JScript） · 家族归属 `MassLogger-JS`（MalwareBazaar 标签：`js, MassLogger`） · 样本明文层无直接可见 C2 URL（最终调用参数经过编码分隔与巨量垃圾指令表掩盖） · 样本 SHA-256：`b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba`（原始归档 ZIP SHA-256：`80c632eb262fbb32edcebcb554780220e8b5b1c0cf9c663aa6d8e958d1d9870d`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MassLogger-JS_b0a3a6f22d09_b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MassLogger-JS_b0a3a6f22d097483.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商贸采购单编号 `.JS` 附件诱骗触发

* **行为序列与强迫交互**：
  1. 攻击者以采购订单编号格式 `PO-2062060 - HOWYOU.JS` 包装 JScript 投递载体，诱导商务或采购人员双击核验附件。
  2. 在未拦截 `.js` 脚本直接运行的终端环境中，双击文件即交由 `wscript.exe` 解析执行（文件内不含假密码弹窗或网页登录框 UI）。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文或界面弹窗话术（诱饵主题体现于原档案记录的投递文件名 `"PO-2062060 - HOWYOU.JS"`）。

#### 阶段 2：Unicode 框线注释块与 `asmdb` 指令表膨胀规避

* **行为序列与强迫交互**：
  1. 脚本首部以超过 1,000 字节的双线 Unicode 框线字符块注释（`/* ═════...`）开篇，全文件共穿插 `2,665` 段 `/* ... */` 块注释稀释代码密度。
  2. 主体借用开源汇编指令数据库 `asmdb` 结构的超大 JSON/JS 文本（如 `VEX.128.F2.0F38.W0 49/r`、`AMX_...`）将体积膨胀至 `4.48 MB`，并反复注入标记串 `vNPoEhpv`、特殊 Unicode 符号（`❉⋈ೂ`）与假名/汉字乱码数组，使浅层静态特征扫描和截断式分析仅看到无害指令元数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：拆分拼接 COM 对象并隐藏窗口执行凭据窃密器

* **行为序列与强迫交互**：
  1. 在数兆字节的指令表噪声中段，脚本通过固定 Unicode 分隔符 `\u264B` 拆分拼接字符串并结合 `eval` 与 `WScript.ScriptName` 组装核心执行上下文，实例化 `ActiveXObject` 控制对象。
  2. 末尾调用对象方法 `daYab.Run(..., 0, false)` 将多段去分隔符后的命令参数以隐藏窗口异步启动；据 MalwareBazaar 家族归属与原档案关联，最终部署商业键盘记录与凭据窃密家族 `MassLogger`（面向浏览器、邮件客户端、即时通讯及剪贴板凭据窃取；具体外联端点隐藏于运行时拼接字符串中，静态明文层不直接可见）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双线框线填充与 `asmdb` 混杂结构锚点（核验自本地实样 `b0a3a6f2...js`，4,477,311 字节）**：

```text
Magic / Size : 0x2f2a20e2 ('/* ═...') | 4,477,311 bytes | 7 lines
Comment Bloat: 2,665 /* ... */ blocks (leading 1,016-byte Unicode box-drawing banner)
Chaff Schema : this.asmdb instruction database records ("VEX.128.F2.0F38.W0 49/r", "AMX_...")
               mixed with marker "vNPoEhpv", symbols, and Japanese kana filler arrays
Exec Anchor  : split("\u264B") -> new ActiveXObject(...) / eval(...) / WScript.ScriptName
               -> daYab.Run(cyOt.split("\u264B\u264B\u264B").join("") + ..., 0, false)
```

* **对抗机制与防御缓解**：
  * **核心机理（防御规避 / 执行）**：利用巨型良性技术数据模板（`asmdb`）结合高密度 Unicode 框线注释与非 ASCII 分隔符，将有效载荷隐藏在 4.48 MB 脚本深处，突破扫描器文件大小截断窗口与常规词法特征。
  * **防御缓解措施**：静态检测流水线应在剥离全量块注释与重复静态字典表后，对整个脚本全文扫描 `ActiveXObject`、`eval` 及 `Run(..., 0)` 等执行汇聚点；终端应禁用 `.js` 默认由 `wscript.exe` 直接解释运行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba`）：[https://bazaar.abuse.ch/sample/b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba/](https://bazaar.abuse.ch/sample/b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba/)
  * 样本与归档校验：解包实样 SHA-256 `b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba`（`4,477,311` 字节）；原始加密归档 ZIP SHA-256 `80c632eb262fbb32edcebcb554780220e8b5b1c0cf9c663aa6d8e958d1d9870d`（`2,100,744` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MassLogger-JS_b0a3a6f22d09_b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MassLogger-JS_b0a3a6f22d097483.js`
