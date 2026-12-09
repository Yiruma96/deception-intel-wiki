# [事件] 哥伦比亚仿冒Nequi充值钓鱼网页与虚假转账凭证界面欺诈

* **攻击类型**：金融欺诈 · 搜索引擎投毒仿冒钱包充值钓鱼网页 × 伪造或过期转账截图凭证欺诈商户
* **活跃时间与地区**：2024 年 5 月 31 日（哥伦比亚国家警察 CSIRT-PONAL 发布第 009 号安全通报；Nequi 官方帮助中心持续更新针对虚假转账凭证的核验指南） · 哥伦比亚 · 具体发案数与涉案金额原文未披露
* **涉事软件与样本**：被仿冒移动钱包与支付生态包括 **Nequi**（以及其关联互通的 **Bancolombia**、**QR Negocios** 商家码与 **llaves** 账户体系）；攻击渠道涉及网页搜索引擎仿冒充值访问链接及伪造/篡改的 Nequi 转账凭证截图（原文未披露具体钓鱼域名、恶意安装包或文件哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索引擎投放仿冒充值链接或线下消费备好假凭证截图

* **行为序列与强迫交互**：
  1. **分支一（搜索引擎仿冒 Nequi 充值钓鱼）**：针对习惯通过网页为 Nequi 数字钱包充值的用户，攻击者在搜索引擎结果页布局高度仿冒 Nequi 官方充值入口的访问链接，等待用户检索「Nequi 充值」时误点进入。
  2. **分支二（虚假转账凭证欺诈收款方）**：在面对面或远程商品交易中，不法分子事先准备经过修改的 Nequi 付款凭证图像，或保存超过时效（超过 5 分钟）的旧版交易截图（pantallazo）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：误入仿冒充值网页或向收款方出示伪造/过期付款截图

* **行为序列与强迫交互**：
  1. **分支一（仿冒充值页交互）**：受害者从网页搜索引擎点击仿冒链接后进入虚假 Nequi 充值界面，页面模仿官方充值流程引导受害者输入钱包手机号、登录密码及充值相关敏感凭据。
  2. **分支二（假凭证出示交互）**：假冒买家的欺诈者向商户展示已修改金额、收款人或时间信息的伪造 Nequi 付款截图，试图制造「已向商户 QR Negocios、Bancolombia/Nequi 账户或 llaves 完成付款」的假象。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：套取钱包登录凭据或推诿阻挠官方二维码实时核验

* **行为序列与强迫交互**：
  1. **分支一（凭据窃取）**：仿冒 Nequi 充值网页在后台截获受害者提交的钱包访问凭据或充值资金流向控制权。
  2. **分支二（阻挠官方 QR 核验）**：根据 Nequi 官方机制，真实付款成功凭证上的核验二维码（QR verificador）自用户进入「Detalle del movimiento（交易详情）」起仅 **5 分钟**内有效且每次打开都会刷新，用户始终可在应用内查询最近 **30 天**的交易记录。为防止被收款方识破假截图（若在官方 App 点击右下角 `$` → `Comprobar un pago` 扫描，篡改或超时的假凭证会触发 `¡Este QR no es válido!` 或 `¡No reconocemos este QR!` 报错），欺诈者往往声称自己「无法向商户展示实时凭证或无法重新生成凭证」，拒绝现场重新打开 Nequi 交易详情刷新二维码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 在面对面付款核验环节，欺诈者常以「无法向你展示凭证或无法重新生成（"no pueden mostrarte el comprobante o volverlo a generar"）」为借口拒绝重新打开 App 生成实时动态二维码，仅提供静态截图（"un pantallazo o un comprobante de hace mucho tiempo"）。

![阶段 3 实景（报告原图）：Nequi 官方应用主界面右下角「$」核验入口与「Clave dinámica」动态码栏](../../../assets/report_screenshots/p3_ff/ayuda-nequi-com-co-239079014b_6bb18996.png)

![阶段 3 实景（报告原图）：Nequi 官方应用「$」菜单中的「Comprobar un pago（核验付款）」选项界面](../../../assets/report_screenshots/p3_ff/ayuda-nequi-com-co-239079014b_3d726ceb.png)

![阶段 3 实景（报告原图）：Nequi 官方应用「Escanea Qr」凭证二维码核验扫描界面（含 5 分钟有效期内通过相机或相册「Imagen」核验入口）](../../../assets/report_screenshots/p3_ff/ayuda-nequi-com-co-239079014b_63c8b873.png)

#### 阶段 4：钱包资金被盗转或商户在未实收款项下交付货物

* **行为序列与强迫交互**：
  1. 误入仿冒 Nequi 充值钓鱼网页的用户因泄露钱包凭据或误向欺诈账户操作充值，导致 Nequi 钱包资金蒙受损失。
  2. 未通过 Nequi 官方 `$` → `Comprobar un pago` 核验凭证二维码及真实账户余额变动的商户，仅凭对方手机屏幕上的伪造或过期截图放行货物，最终在未实际收到款项的情况下蒙受货损。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Boletín Informativo No. 009 - Alerta Posible Estafa de recargas cuentas NEQUI (CSIRT-PONAL)](https://cc-csirt.policia.gov.co/alertas-tips/2024/i-trimestre/boletin-informativo-no-009-alerta-posible-estafa-d)
  * [¿Cómo saber si un pago hecho desde Nequi es real? (Nequi)](https://ayuda.nequi.com.co/hc/es/articles/34035891603341--C%C3%B3mo-saber-si-un-pago-hecho-desde-Nequi-es-real)
