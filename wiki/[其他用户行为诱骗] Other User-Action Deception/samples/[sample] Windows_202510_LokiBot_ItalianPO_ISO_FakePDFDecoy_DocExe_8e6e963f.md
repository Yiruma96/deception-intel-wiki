---
title: "Windows 2025-10 LokiBot 意大利采购单光盘镜像 Ordine di acquisto.iso（内嵌 _DOC.EXE 与真假发票混排实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "LokiBot-ISO-Container"
sha256: 8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d
first_seen: "2025-10-02"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8e6e963f685974c7\\8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.iso"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["iso-container-motw-bypass", "doc-exe-double-extension", "sfx-self-extracting-dropper"]
coercion_mechanisms: ["italian-purchase-order-lure", "business-invoice-attachment"]
evasion_techniques: ["iso-motw-propagation", "doc-double-extension-masquerade", "sfx-packed-payload"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2025-10 LokiBot 意大利采购单光盘镜像 Ordine di acquisto.iso（内嵌 _DOC.EXE 与真假发票混排实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d` |
| **归档 SHA-256（MalwareBazaar）** | `8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d` |
| **原始文件名 / 类型** | `Ordine di acquisto_(PO_109228)_doc.iso` / `iso`（`1,333,248` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `LokiBot-ISO-Container` |
| **首次捕获日期 / 情报标签** | `2025-10-02` / `AgentTesla, bot6670375909, iso, Lokibot, PO109228, Spam-ITA` |
| **本地解包实样路径** | [8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.iso](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8e6e963f685974c7/8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.iso) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8e6e963f685974c7\8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.iso`) |
| **本地原始加密归档路径** | [8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.zip`) |
| **挂载父页面** | [[[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马]] |

## 2. 实样深度逆向摘要

2025-10-02 捕获的意大利商贸采购单光盘镜像诱饵 **`Ordine di acquisto_(PO_109228)_doc.iso`**（`LokiBot`）。解压分析镜像目录结构可见，攻击者在 ISO 根目录下同时置入双扩展名木马可执行体 **`ORDINE DI ACQUISTO_(PO_109228)_DOC.EXE`**、辅助体 **`Oct1.exe`** 与看似正常的意大利供应商发票 **`Fattura_Berner_1483470414_del 30.09.2025.PDF`**，利用 ISO 镜像挂载后内部文件不继承 Mark-of-the-Web（MotW）标记及文档名伪装诱导双击运行 `LokiBot`，盗取 100+ 款浏览器、FTP、SSH 与邮件客户端存储密码。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`iso` / `1,333,248` 字节
- ISO 内部文件布局铁证：同时封装 `ORDINE DI ACQUISTO_(PO_109228)_DOC.EXE`、`Oct1.exe` 与掩护文件 `Fattura_Berner_1483470414_del 30.09.2025.PDF`。

## 4. 真实诱导与攻击链还原

以意大利语采购订单附件投递 `.iso` -> 双击由 Windows 自动挂载为虚拟光驱 -> 受害者看到 `ORDINE DI ACQUISTO_DOC` 与发票 PDF 混排而放松警惕点击运行 -> `LokiBot` 瞬间收割全机应用凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 扫描 `.iso` 容器内出现 `*_DOC.EXE` 双语义可执行体与发票命名混排直接标黑；`HSDR` 对由刚挂载的虚拟光驱盘符直接启动的未签名 EXE 强制拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — ISO 是未加密的明文容器，字符串层可直接提取双扩展名伪装和 SFX Setup 自解压执行配置，因此静态规则有可判定的证据面，故保留 SG；但内层 EXE 的实际窃密行为仍需沙箱补足。
- **落盘二进制精确校验**：`SHA-256 = 8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8e6e963f685974c7/8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.iso)

**实证复核摘要**：本地实体是一个 1,333,248 B 的明文 ISO 镜像，SHA-256 与文件名一致且没有任何签名证书，字符串层可完整提取到容器和封装粒度。可验证的事实只到「意大利采购单文件名伪装 + SFX 自解压 + 两条 Setup 执行配置」这条投放链：伪装名 `&ORDINE DI ACQUISTO_(PO_109228)_DOC[.]EXE`、组件 `sfxzip[.]exe` 与 `Setup=PO_1072[.]exe`/`Setup=Oct1[.]exe`，符合通过 ISO 挂载绕过 MOTW 的典型手法。内层 EXE 的窃密行为、C2 与持久化在 ground_truth 中没有任何字节印证，原报告给出的 LokiBot 家族归属、「真假发票混排」及多应用凭据窃取定性，都属于无法验证的推断。整个样本未见假密码弹窗或网页登录框字符串，但提取结果均为 ASCII、UTF-16 资源文本的覆盖有限，结合初筛标记 E6-CRED-DROPPER-NO-PASSWORD-BOX-UI，应把它从「密码框诱导」重分类为静默窃密投放子轨。

**本地磁盘实测证据锚点**：
- 本地实体是一个 1,333,248 B 的 ISO 镜像，actual_sha256=8e6e963f…acc9d 与文件名一致，bin_certs 为空，即没有任何签名证书；该文件首 16 字节全为零（magic 字段），与 ISO9660 典型的前导零填充结构相符。
- 在字符串层提取到伪装文件名 `&ORDINE DI ACQUISTO_(PO_109228)_DOC[.]EXE`，即文档后缀与可执行后缀叠加的双扩展名，以及 `sfxzip[.]exe`、`Setup=PO_1072[.]exe`、`Setup=Oct1[.]exe`，可证实它是自解压封装，并在解压后拉起两个内嵌 EXE。
- 其余可见字符串只有 USER32/GDI32/ADVAPI32/SHELL32/ole32/SHLWAPI/COMCTL32/KERNEL32/gdiplus 等系统 DLL，以及标准清单命名空间 `hxxp://schemas[.]microsoft[.]com/SMI/2005/WindowsSettings`，未见 LokiBot 标识、C2 或持久化字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 把该样本的家族定性为 LokiBot / LokiBot-ISO-Container，并称其具有 Windows-MultiApp-Credential-Stealer 行为；但 ground_truth 字符串层不含任何家族标识、凭据窃取特征串或 C2，因此无法用本地字节证实该家族归属。
- 原 MD 称镜像内有「真假发票混排实样」，但 ground_truth 只出现单个伪装文件名 `&ORDINE DI ACQUISTO_(PO_109228)_DOC[.]EXE` 与两个 SFX Setup 目标，没有任何发票文档实体证据；批次文件名标注的 FakePDFDecoy 也与实测的 DOC 后缀不符。
- 原 MD 把归档 zip 与 ISO 实样标注为同一 SHA-256，但 ground_truth 只核验了 ISO 本体的哈希（与文件名一致），未提供归档文件的哈希；若 zip 是二次打包，二者同哈希不合常理，需要复核。
- ground_truth 的 bin_beh 提取结果均为 ASCII 字符串，未见 UTF-16 资源文本，因此判断「无密码框 UI」时须承认提取覆盖面存在盲区，不能仅凭缺失字符串直接完成定性。
<!-- CLAUDE_AUDIT_END -->
