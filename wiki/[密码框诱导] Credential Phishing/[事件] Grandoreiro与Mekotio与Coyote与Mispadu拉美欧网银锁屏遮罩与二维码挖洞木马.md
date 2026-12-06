# [事件] Grandoreiro、Mekotio、Coyote 与 Mispadu 拉美欧网银锁屏遮罩与二维码透明挖洞木马

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 巴西、墨西哥、阿根廷、西班牙、葡萄牙等 60+ 国个人与企业网银
* **涉事软件与样本**：`Grandoreiro`（MSI `305e220e1f1cb506c32bb509f246515e3cba7ec1dabae95298f358d26654bfa6`、核心 DLL `4f90de1a174397518c3ddc27fc9ac05c819d28513555a5e50555e10098971503`）、`Mekotio`（Cloud Run MSI `ed9f268ba7acdcbaeedd40a5c538c6a2637fd41a546363ed7587a6c2e5cdf02b`、DLL `b45d8630d54c8d39e3554e0c5a71003d818617e07953520a8638f0935f04dc85`）、`Coyote` / `Water Saci` WhatsApp 蠕虫分支（`ComprovanteSantander` `.lnk` `2150f38c436eabebd3a93b3ace1064315153c882ce763991b6d0fb798766e0db`、群发脚本 `tadeu.ps1` `1fc9dc27a7a6da52b64592e3ef6f8135ef986fc829d647ee9c12f7cea8e84645`）与 `Mispadu`

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | **邮件线**：伪造税务局高额罚款通知、墨西哥 `CFDI` 电子税务发票或限时五折交通超速罚单；**WhatsApp 蠕虫线**（`Coyote` / `Water Saci`）：劫持熟人会话自动群发工程报价单压缩包，并专门叮嘱“仅限在电脑端打开且需在 Chrome 点击保留危险文件”。 | **【伪造税务罚单、电子发票与强制电脑打开话术】**<br>税务罚款：「Asunto: Multa Registrada en su Documento 827716」「resultando en una multa de $89.514,02.」<br>电子发票：「Recibió un Comprobante Fiscal Digital (CFDI).」<br>交通罚单：「¡Multa de Tránsito Inminente!」「Fecha límite para descuento del 50%」<br>WhatsApp 诱导：「Visualização permitida somente em computadores. Caso esteja utilizando o navegador Chrome, poderá ser solicitado para 'Manter' o arquivo」 |
| **2. 诱导进入/下载** | 经地理围栏（非目标国 IP 返回空白 PDF）与系统语言校验后，通过 MSI、Squirrel 更新包、Nim 内存加载器或 WebDAV `.url` 静默驻留；在受害者未打开内置列表中的 1,700+ 家网银窗口前完全不连 C2 保持静默。 | — |
| **3. 端内强迫交互** | 一旦监测到前台打开网银，`Coyote` 静默拉起显示设置将系统缩放强制改为 `100%` 消除遮罩错位，`Grandoreiro` 则录制受害者 5 秒真实鼠标移速规避风控；随后弹出隐藏任务栏、冻结物理键鼠的**全屏蓝色假系统更新锁屏遮罩**拖延时间，并在后台发起转账触发二次核验时，调用 `CreateHoleInWindow`（`QRCODE BURRACO`）**在伪造界面上挖出透明窗口精准透出底层真网银二维码**，或弹出高仿安全模块框索要动态口令与电子签名。 | **【全屏假系统更新锁屏与电子签名索取遮罩】**<br>全屏蓝屏锁死：「Atualizando o Windows」「Não desligue o computador. Isso pode levar alguns minutos.」（或「Working on updates…」）<br>遮罩索取令牌：「Informe sua assinatura eletrônica para continuar.」 |
| **4. 盗刷/收割** | 毫秒级回传动态令牌（2FA Token）与电子签名完成企业及个人网银大额划转，同时劫持本机浏览器中的 WhatsApp Web 会话向全部联系人自动横向扩散压缩包。 | — |

### 汇聚信源与样本
* [ESET Research: Global Operation Disrupting Grandoreiro Banking Trojan & Technical Analysis (2024-01)](https://www.welivesecurity.com/en/eset-research/eset-takes-part-global-operation-disrupt-grandoreiro-banking-trojan/)
* [Kaspersky Securelist: Coyote — Multi-Stage Banking Trojan Abusing Squirrel & Nim (2024-02)](https://securelist.com/coyote-multi-stage-banking-trojan/111846/)
* [Cisco Talos: Mekotio & Astaroth Abusing Google Cloud Run & Mexican CFDI TimbreStealer/Mispadu (2024-02)](https://blog.talosintelligence.com/google-cloud-run-abuse/)
* [Trend Micro: Mekotio Expands Targets via Traffic Fine & Lawsuit Lures (2024-09)](https://www.trendmicro.com/en_us/research/24/i/banking-trojans-mekotio-looks-to-expand-targets--bbtok-abuses-ut.html)
* [Kaspersky Securelist: Grandoreiro Banking Trojan Returns with Mouse-Speed Cloning & QR Hole-Punching (2024-10)](https://securelist.com/grandoreiro-banking-trojan/114257/)
* [ESET Welivesecurity: Fake AFIP Tax Fine Emails Distributing Grandoreiro (2025-06)](https://www.welivesecurity.com/es/estafas-enganos/correos-falsos-suplantan-afip-troyano-bancario-grandoreiro/)
* [Kaspersky Securelist: Maverick / Coyote Banker Distributing via WhatsApp with Transparent QR Overlays (2025-10)](https://securelist.com/maverick-banker-distributing-via-whatsapp/117715/)
* [Trend Micro: Water Saci Self-Propagating WhatsApp Banking Campaign Analysis (2025-12)](https://www.trendmicro.com/en/research/25/l/water-saci.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] WinLNK_Guildma_2026MixedCaseLnk_112d8708|[sample] WinLNK_Guildma_2026MixedCaseLnk_112d8708（2026-11-05 拉美银行木马Guildma混排大小写后缀.lNk快捷方式：最小化cmd触发网银覆盖载荷）]]（`sha256:112d870878ff` · 本地实样已落盘）
