---
title: "Web 西班牙语外贸订单规范 334KB 重度混淆 HTML Smuggling 实样（desckvbrat[.]com[.]br / d9fab11c）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Web
family: "LatAm-B2B-HTMLSmuggling"
sha256: d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b
first_seen: "2024-09-23"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d9fab11ca4564355\\d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b.htm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b.zip"
attack_surface: ["browser-rendered-html", "obfuscated-javascript", "b2b-order-spec-lure"]
coercion_mechanisms: ["spanish-b2b-order-spec-lure"]
evasion_techniques: ["obfuscator-io-hex-array", "control-flow-flattening", "large-file-bulk-padding"]
solvable_layers: ["SG", "HSDR"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Web 西班牙语外贸订单规范 334KB 重度混淆 HTML Smuggling 实样（desckvbrat[.]com[.]br / d9fab11c）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b` |
| **原始交付文件名 / 归档** | `d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b.htm` |
| **归属家族 / 赛道** | `LatAm-B2B-HTMLSmuggling` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2024-09-23`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `342,080` 字节 |
| **本地落盘路径（永久留存）** | [d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b.htm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d9fab11ca4564355/d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b.htm) |
| **本地归档路径** | [d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b.zip) |
| **父级事件档案** | [[[事件] 伪造Microsoft Azure信息保护与Outlook登录动画HTML附件定向窃取外交政务凭据]] |

## 2. 核心发现摘要

334 KB 拉美/西语外贸定向攻击 HTML Smuggling 样本（标题 `Especificacin del pedido y perfil de la empresa`——“订单规范与公司简介”，关联巴西域标签 `desckvbrat[.]com[.]br`）。与 `2c132f6b`（2026 类工程语义混淆）形成鲜明代际对照，本样本采用经典 `obfuscator.io` 式重度控制流平坦化与多参十六进制查表（`_0x201916(0x540, 0x4cd, ...)`），将完整二阶段载荷/钓鱼逻辑打包进 334 KB 单 HTML 附件绕过邮件二进制附件过滤。

## 3. 逆向与静态结构实证

- 重度控制流混淆与 334 KB 载荷包裹：尾部逻辑布满多参十六进制查表函数与算术常量折叠（`-0x1b49+-0xcc9*-0x1+0x10*0xe8`），以超大单文件体积包裹编码后二阶段窃密/银行载荷。
- 西语外贸 B2B 话术：瞄准进出口与采购部门，以“订单规范及公司资质档案”作为高打开率邮件附件诱饵。
- 代际混淆对照锚点：与 2026-05 `2c132f6b` 并置展示 2024 -> 2026 HTML Smuggling 从高熵 `_0x` 混淆向低熵类 LLM 语义变量名演进的清晰轨迹。

## 4. 完整诱导与攻击链还原

外贸询盘邮件附带 334 KB `.htm` 附件 -> 绕过针对 `.exe`/`.zip` 的邮件网关拦截 -> 本地浏览器解混淆并动态合成/触发恶意下载或登录窃密页面。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-HTML-Smuggling`, `Web-B2B-Trade-Phish`
- **诱导心理机制**：`spanish-b2b-order-specification-lure`
- **对抗逃逸特征**：`334kb-heavy-js-obfuscator-packing`, `hex-array-control-flow-flattening`, `embedded-payload-smuggling`
- **分层落地判定**：`SG` 针对 >150 KB 本地 `.htm` 含高频 `_0x` 查表与算术控制流平坦化直接标黑；`page-tagger` 监控本地 `.htm` 运行后产生的 Blob 自动下载或凭据表单渲染；`3B-Agent` 结合外贸附件场景阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 该样本是未加密的明文 HTML，页面内嵌 obfuscator.io 风格的 `_0x` 十六进制数组和控制流平坦化脚本，静态字节层可以直接观测到混淆特征，因此保留 SG；但完整的载荷逻辑需要解混淆后才能确认，超出了本批静态证据的边界。
- **落盘二进制精确校验**：`SHA-256 = d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d9fab11ca4564355/d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b.htm)

**实证复核摘要**：ground_truth 只证实该文件是 342,080 字节的明文 HTML（魔数 `<!DOCTYP`），页面头部是西语「订单规范与企业简介」诱饵，has_pwd_input=false，没有任何密码框或登录 UI，因此「密码框诱导」赛道不成立。文件尾是 obfuscator.io 风格的 `_0x` 十六进制数组与控制流平坦化脚本，静态层可以依据混淆特征告警，但 urls 为空，且完整 334KB 脚本还没有解混淆，HTML Smuggling 的内嵌载荷与分发域名无法在本批证据下得到确认，这属于 static_metadata_plus_beh_boundary 的静态分析边界。据此将样本重新归类为无 UI 的信息窃取投递类；在动态侧，还需要依靠 HSDR 渲染执行并观测 Blob 落盘，才能形成闭环证据。

**本地磁盘实测证据锚点**：
- 落盘文件 d9fab11ca4564355….htm 实测为 342,080 字节，SHA-256 d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b 与文件名自洽，魔数 3c21444f43545950 对应明文 `<!DOCTYP` 前缀，属于未加密的 HTML。
- 文本头是西语标题「Especificación del pedido y perfil de la empresa」（订单规范与企业简介）的居中排版诱饵页；GT（ground_truth）摘录显示为 “Especificacin”，疑为编码截断；has_pwd_input=false，没有密码输入字段。
- 文本尾是 obfuscator.io 风格的 `_0x…` 十六进制实参数组和控制流平坦化 JavaScript，放在 `try/catch` 内；urls 为空，没有提取到域名或链接。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题和正文声称分发域名为 desckvbrat[.]com[.]br，但 ground_truth 的 urls 为空，全文中也没有提取到任何外链或域名，因此无法用本地字节验证该 IOC。
- MD 将该样本归入「密码框诱导」赛道，但 ground_truth 显示 has_pwd_input=false，页面没有密码输入框，也没有网页登录表单，因此赛道标注与实测不符。
- MD 断言存在 embedded-payload-smuggling，但 ground_truth 只提供了文本首尾片段，没有看到 Blob、atob、download 等载荷落地调用，也没有载荷字节，因此 HTML Smuggling 结论仍属解混淆前的推断。
- MD 的 solvable_layers 包含 page-tagger，却遗漏了 HSDR：页面文本是正常的西语订单诱饵，没有凭证 UI，page-tagger 没有可打标的对象；如果脚本执行后产生 Blob 落盘，端侧动态层（HSDR）才是关键覆盖点。
<!-- CLAUDE_AUDIT_END -->
