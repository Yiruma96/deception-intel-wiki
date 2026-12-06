---
title: "Windows 2025-10 LokiBot 意大利采购单光盘镜像 Ordine di acquisto.iso（内嵌 _DOC.EXE 与真假发票混排实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "LokiBot-ISO-Container"
sha256: "8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d"
first_seen: "2025-10-02"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8e6e963f685974c7\8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.iso"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.zip"
parent_page: "[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马.md"
attack_surface: ["Windows-ISO-OpticalMount-MotWBypass", "Windows-MultiApp-Credential-Stealer"]
coercion_mechanisms: ["italian-purchase-order-iso-decoy-pairing"]
evasion_techniques: ["iso-container-motw-propagation-evasion", "doc-exe-double-suffix-masquerade"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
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
