# [sample] ClickFix 2026-04 巴西警务司法征询公函 PDF 跨载体跳转裸 IP ClickFix 着陆页实样（8aae82df）

* **攻击类型**：ClickFix 命令诱导 · 仿冒司法警务文书 PDF 跨载体引流
* **活跃时间与地区**：首次捕获日期 `2026-04-07`（PDF 元数据生成时间 `2026-04-02`，文书落款时间 `2026-03-26`，来源：MalwareBazaar 在野样本）· 巴西（圣保罗州与阿拉戈斯州执法机构仿冒；定向指向本地企业实体）· 原档案未披露实际感染规模与涉案金额
* **涉事软件与样本**：单页 PDF 诱饵文档（元数据标题 `OFÍCIO REQUISITÓRIO - PCSP/PCAL`，伪冒巴西圣保罗州民事警察局与阿拉戈斯州民事警察局网络犯罪侦查部门 `DRCI/DEIC` 联合司法传票）；关联恶意家族 `LatAm-Gov-PDF-ClickFix`；档案关联情报域 `oficiospolicia[.]com` 及巴西阿拉戈斯州政府域 `sg[.]plantaalagoas[.]al[.]gov[.]br`；文档内嵌外部链接跳转目标裸 IP 地址 `hxxps://104[.]249[.]10[.]197/index[.]php`；SHA-256 `8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c`（文件大小 `584,213` 字节；本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/LatAm-Gov-PDF-ClickFix_8aae82dfe337_8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/LatAm-Gov-PDF-ClickFix_8aae82dfe337761e.pdf`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒警方司法征询公函投递定向 PDF 诱饵

* **行为序列与强迫交互**：
  1. 攻击者通过邮件等渠道向目标企业（PDF 文本中点名针对巴西企业 `REAL P.B SOLUCOES E TECNOLOGIA LTDA` 及高管 `Lesley Bezerra`）投递 584 KB 单页 PDF 公函。
  2. 文档完整套用巴西圣保罗州与阿拉戈斯州民事警察局网络犯罪调查科（DRCI/DEIC）抬头、调查案号（`IPL 045/2026-DRCI`）、企业工商与域名信息（`rp3bank[.]com[.]br`）及伪造 ICP-Brasil 数字签名验证号，以此营造官方刑事调查的强迫性威慑。
* **真实诱骗原话 / 界面文案**：

> **【伪造警方公函抬头与传唤主体文案（葡萄牙语）】**
> * `"POLÍCIA CIVIL DO ESTADO DE SÃO PAULO / POLÍCIA CIVIL DO ESTADO DE ALAGOAS — Delegacia de Repressão aos Crimes de Informática — DRCI/DEIC — Cooperação Interestadual PCSP/PCAL"`（“圣保罗州民事警察局 / 阿拉戈斯州民事警察局 — 网络犯罪侦查科 — DRCI/DEIC — PCSP/PCAL 跨州合作”）
> * `"OFÍCIO REQUISITÓRIO Nº 1044/2026 — DRCI/DEIC/PCSP-PCAL"`（“第 1044/2026 号征询公函 — DRCI/DEIC/PCSP-PCAL”）
> * `"A Polícia Civil do Estado de São Paulo, em cooperação com a Polícia Civil do Estado de Alagoas... vem por meio deste INTIMAR a pessoa jurídica REAL P.B SOLUCOES E TECNOLOGIA LTDA... a prestar esclarecimentos no âmbito do procedimento investigatório abaixo descrito:"`（“圣保罗州民事警察局与阿拉戈斯州民事警察局合作……特此传唤法人实体 REAL P.B SOLUCOES E TECNOLOGIA LTDA……就下述调查程序作出说明：”）
> * `"AUTENTICAÇÃO DIGITAL: 00A8-FB22-8871-CE99 / Assinado via ICP-Brasil: DEL. MARCOS ANTÔNIO DE SOUZA — PCSP/PCAL."`（“数字认证：00A8-FB22-8871-CE99 / 经 ICP-Brasil 签署：警官 MARCOS ANTÔNIO DE SOUZA — PCSP/PCAL。”）

#### 阶段 2：借“司法保密限制”诱导点击公函内嵌裸 IP 链接

* **行为序列与强迫交互**：
  1. 公函关键证据或子域信息栏刻意标注“因涉密信息隐藏”（`Oculto por informação sob sigilo`），并在页面底部设置醒目的限制访问警告框与“访问公函内容”按钮。
  2. 受害者点击按钮后，触发 PDF 文档 `/Link` 注释中绑定的外部 `/URI` 动作，从本地 PDF 阅读器跨载体跳转至公网裸 IP 着陆页 `hxxps://104[.]249[.]10[.]197/index[.]php`。
* **真实诱骗原话 / 界面文案**：

> **【司法保密限制警告与跳转按钮文案（葡萄牙语）】**
> * `"⚠ ACESSO RESTRITO — CÓDIGO DE PROCESSO PENAL"`（“⚠ 受限访问 — 刑事诉讼法”）
> * `"Conteúdo sob sigilo judicial (Art. 201, § 6º, CPP)."`（“内容受司法保密令约束（《刑事诉讼法》第 201 条第 6 款）。”）
> * `"Liberação exclusiva mediante autenticação institucional PCSP/PCAL."`（“仅限通过 PCSP/PCAL 机构认证后解锁。”）
> * `"ACESSAR CONTEÚDO DO OFÍCIO"`（“访问公函完整内容”）

#### 阶段 3：裸 IP 着陆页触发 ClickFix 人机/系统校验诱导

* **行为序列与强迫交互**：
  1. 按归档情报与家族关联脉络，受害者浏览器打开 `104[.]249[.]10[.]197/index[.]php` 后，着陆页呈现 ClickFix 假浏览器修复或机构认证核验提示，诱导复制并在运行框粘贴执行终端指令。
  2. 注：本单包实样仅为跳转载体 PDF，后续网页着陆页页面内容未包含在本地 PDF 二进制内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：执行末端载荷导致窃密或银行木马感染

* **行为序列与强迫交互**：
  1. 若受害者在后续网页中受骗执行运行框或终端指令，将在目标办公主机植入针对拉美企事业或金融机构的窃密及银行木马载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **无宏无脚本跨载体跳板构造**：
  * 经静态结构与页面内容提取核验，该 584 KB PDF 仅含 1 个页面（元数据由 `Chromium / Skia/PDF m145` 渲染生成），内部不含任何 VBA 宏或 PDF JavaScript 动作，恶意跳转仅通过可点击区域注释的 `/Action /URI` 字段指向公网裸 IP 地址实现，从而规避邮件网关对正文外部链接的直接检测与静态沙箱对脚本行为的告警。
* **高拟真本地化政务定投伪装**：
  * 文书正文包含高度精细的葡萄牙语法律条文引用、真实企业工商登记格式及伪造官方电邮格式，结合跨载体至 ClickFix 验证页的双重过滤流程提升针对企业人员的中招概率。
* **防御判定要点**：针对“仿冒执法/司法机关文书 PDF + 唯一外部 `/URI` 注释指向未备案公网裸 IP 地址”的静态结构特征，以及后续浏览器端出现粘贴运行指引时的异常交互链，需在文档网关与浏览器落地阶段串联阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 在野样本单包实测逆向归档）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c`）：[bazaar.abuse.ch/sample/8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c/](https://bazaar.abuse.ch/sample/8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c/)
  * 样本总库归档（原始加密归档）：[LatAm-Gov-PDF-ClickFix_8aae82dfe337_8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/LatAm-Gov-PDF-ClickFix_8aae82dfe337_8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c.zip)
  * 样本总库归档（解包载荷）：[LatAm-Gov-PDF-ClickFix_8aae82dfe337761e.pdf](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/LatAm-Gov-PDF-ClickFix_8aae82dfe337761e.pdf)
  * 调研语料本地路径：[8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c.pdf](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8aae82dfe337761e/8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c.pdf)
